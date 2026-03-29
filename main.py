import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# ================= CONFIG =================
TOKEN = os.getenv("TOKEN")

PROMO_LINK = "https://t.sliceit.com/s?c=irYwC_h&ic=DSNOX46416"
PROMO_CODE = "DSNOX46416"

CHANNEL = "@joinmoney_earning"  # verify ke liye
CHANNEL_LINK = "https://t.me/joinmoney_earning"  # button ke liye
# =========================================


# ---------- Check Join ----------
async def is_joined(user_id, context):
    try:
        member = await context.bot.get_chat_member(CHANNEL, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False


# ---------- /start ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if not await is_joined(user_id, context):
        text = """
🚫 *Access Locked*

📢 Join the channel first to continue  
⚡ Hurry up – limited time offer!

👇 Join below and verify
"""

        keyboard = [
            [InlineKeyboardButton("📢 Join Channel", url=CHANNEL_LINK)],
            [InlineKeyboardButton("✅ Verify", callback_data="verify")]
        ]

        await update.message.reply_text(
            text,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        return

    await send_main(update, context)


# ---------- Main Message ----------
async def send_main(update, context):
    text = f"""
👋 *स्वागत है!*

💰 *Earn ₹250 FREE Instantly*

━━━━━━━━━━━━━━━━━━

🇬🇧 *English Steps*
1. Install the App  
2. Create Account  
3. Make UPI Payment  
4. Send ₹1 to Friend  
5. Get ₹250 Cashback 💸  

━━━━━━━━━━━━━━━━━━

🇮🇳 *Hindi Steps*
1. App install करो  
2. Account बनाओ  
3. UPI payment करो  
4. ₹1 भेजो  
5. ₹250 cashback पाओ 💸  

━━━━━━━━━━━━━━━━━━

🇮🇳 *Telugu Steps*
1. App install చేయండి  
2. Account create చేయండి  
3. UPI payment చేయండి  
4. ₹1 పంపండి  
5. ₹250 cashback పొందండి 💸  

━━━━━━━━━━━━━━━━━━

⚡ *Limited Offer — Hurry Up!*
"""

    keyboard = [
        [InlineKeyboardButton("📋 Copy Promo Code", callback_data="copy_code")],
        [InlineKeyboardButton("💸 Open Now", url=PROMO_LINK)]
    ]

    if hasattr(update, "message"):
        await update.message.reply_text(
            text,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    else:
        await update.callback_query.message.reply_text(
            text,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )


# ---------- Verify ----------
async def verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id

    if await is_joined(user_id, context):
        await query.answer("✅ Verified Successfully!", show_alert=True)
        await send_main(update, context)
    else:
        await query.answer("❌ Join channel first!", show_alert=True)


# ---------- Copy Code ----------
async def copy_code(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer(text=f"📋 Promo Code: {PROMO_CODE}", show_alert=True)


# ---------- Run Bot ----------
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(verify, pattern="verify"))
app.add_handler(CallbackQueryHandler(copy_code, pattern="copy_code"))

print("Bot is running...")
app.run_polling()