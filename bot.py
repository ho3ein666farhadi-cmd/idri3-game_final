import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.constants import ParseMode
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN", "7973597877:AAGVVE4TSQ9MA5V1KpJ0gkDY77FH3aFVQ8Y")
CREATOR_TG = "@ldri3"
CREATOR_YT = "@3dri33"

if not BOT_TOKEN:
    logger.error("❌ BOT_TOKEN موجود نیست!")
    exit(1)

logger.info(f"✅ Bot Token: {BOT_TOKEN[:20]}...")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    logger.info(f"👤 User: {user.first_name} ({user.id})")
    
    keyboard = [
        [InlineKeyboardButton("🎮 بازی شروع کنید!", callback_data="play_game")],
        [InlineKeyboardButton("💰 درآمد", callback_data="earnings")],
        [InlineKeyboardButton("👥 دعوت", callback_data="referral")],
        [InlineKeyboardButton("❓ راهنما", callback_data="help")],
    ]
    
    text = f"""
👋 سلام {user.first_name}!

🎮 **IDRI3 GAME** به خوش‌آمد‌گویت می‌دهد!

💎 **درآمد کنید بدون تلاش:**
🎯 Tap2Earn - تاپ = سکه
📋 Daily Tasks - ماموریت‌های روزانه
👥 Referral - دعوت = بی‌نهایت درآمد
🌐 P2P Network - درآمد پسیو
💰 Farming - سکه بکاری درآمد

📺 دنبال کنید برای هدایا:
📺 YouTube: {CREATOR_YT}
💬 Telegram: {CREATOR_TG}

شروع کنید! 🚀
"""
    
    await update.message.reply_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode=ParseMode.MARKDOWN
    )

async def play_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    text = """
🎮 **بازی IDRI3**

به وب‌اپ بروید و بازی کنید!

https://idri3-game.vercel.app

🎯 دکمه بزرگ 💎 رو کلیک کنید!
"""
    
    keyboard = [[InlineKeyboardButton("▶️ بازی کن", url="https://idri3-game.vercel.app")]]
    
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode=ParseMode.MARKDOWN)

async def earnings(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    text = """
💰 **درآمد شما**

🎮 بازی: $5-$10/روز
👥 معرفی: $10-$100/روز
🌐 P2P Network: $5-$50/ماه
💎 Membership: +2x-10x

📊 **کل: $20-$160/روز**
📅 **ماهیانه: $600-$4800**

تمام منابع درآمد فعال! 💪
"""
    
    keyboard = [[InlineKeyboardButton("⬅️ برگشت", callback_data="back_menu")]]
    
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode=ParseMode.MARKDOWN)

async def referral(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    
    text = f"""
👥 **دعوت دوستان**

لینک شما:
`https://t.me/idri3_game_bot?start={user_id}`

🎁 پاداش:
• هر دوست: 500 سکه
• درآمد شون: 15% برای شما
• بی‌نهایت! 💰
"""
    
    keyboard = [[InlineKeyboardButton("⬅️ برگشت", callback_data="back_menu")]]
    
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode=ParseMode.MARKDOWN)

async def help_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    text = """
❓ **راهنما**

🎮 **بازی:** /start

💰 **درآمد:** 
1. بازی کنید
2. دوستان دعوت کنید
3. P2P بپیوندید

📺 **دنبال:**
YouTube: @3dri33
Telegram: @ldri3

سوالات: ho3ein666farhadi@gmail.com
"""
    
    keyboard = [[InlineKeyboardButton("⬅️ برگشت", callback_data="back_menu")]]
    
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode=ParseMode.MARKDOWN)

async def back_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    keyboard = [
        [InlineKeyboardButton("🎮 بازی شروع کنید!", callback_data="play_game")],
        [InlineKeyboardButton("💰 درآمد", callback_data="earnings")],
        [InlineKeyboardButton("👥 دعوت", callback_data="referral")],
        [InlineKeyboardButton("❓ راهنما", callback_data="help")],
    ]
    
    text = "🏠 **منو اصلی - IDRI3 GAME**\n\nشروع کنید! 🚀"
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode=ParseMode.MARKDOWN)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(play_game, pattern="^play_game$"))
    app.add_handler(CallbackQueryHandler(earnings, pattern="^earnings$"))
    app.add_handler(CallbackQueryHandler(referral, pattern="^referral$"))
    app.add_handler(CallbackQueryHandler(help_menu, pattern="^help$"))
    app.add_handler(CallbackQueryHandler(back_menu, pattern="^back_menu$"))
    
    logger.info("🤖 IDRI3 Bot شروع شد!")
    logger.info("✅ منتظر پیام‌ها...")
    
    app.run_polling()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("🛑 Bot متوقف شد.")
