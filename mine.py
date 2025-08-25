import os
import asyncio
import threading
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# ========= إعدادات =========
TOKEN = os.environ.get("BOT_TOKEN")  # التوكن من Secrets
CHANNEL_ID = "@KKU_Book"

# ✅ التحقق من الاشتراك بالقناة
async def check_membership(user_id, context: ContextTypes.DEFAULT_TYPE):
    try:
        member = await context.bot.get_chat_member(CHANNEL_ID, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

# ✅ دالة البدء
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    is_member = await check_membership(user_id, context)

    if is_member:
        # نص الترحيب
        await update.message.reply_text(
            "#الكتب 📚\n\n"
            "🌿 تجدون هنــا كل مايخص كتب مواد جامعة الملك خالد/ الكتب pdf 📖\n"
            "🗓️ لعام ١٤٤٧هـ . ↓↓↓\n\n"
            "اختر التخصص المطلوب من الأزرار بالأسفل 👇"
        )

        # الأزرار
        keyboard = [
            [InlineKeyboardButton("💻 كلية الحاسب", url="https://t.me/KKU_Book/687")],
            [InlineKeyboardButton("🩺 المسار الصحي", url="https://t.me/KKU_Book/889")],
            [InlineKeyboardButton("🏗️ المسار الهندسي", url="https://t.me/KKU_Book/1040")],
            [InlineKeyboardButton("🧠 علم النفس", url="https://t.me/KKU_Book/1102")],
            [InlineKeyboardButton("📘 تخصص انجليزي", url="https://t.me/KKU_Book/1106")],
            [InlineKeyboardButton("📊 المحاسبة", url="https://t.me/KKU_Book/1204")],
            [InlineKeyboardButton("📚 Unlock 1,2,3", url="https://t.me/KKU_Book/1220")],
            [InlineKeyboardButton("💊 الصيدلة", url="https://t.me/KKU_Book/1234")],
            [InlineKeyboardButton("⚖️ القانون", url="https://t.me/KKU_Book/1333")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text("📂 اختر من القائمة:", reply_markup=reply_markup)
    else:
        await update.message.reply_text("❌ يجب أن تشترك في القناة أولًا!")

# ========= تشغيل البوت =========
async def run_bot():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()  # يخلي البوت شغال للأبد

# ========= ويب سيرفر (لـ UptimeRobot) =========
flask_app = Flask(__name__)

@flask_app.route("/")
def home():
    return "Bot is alive ✅"

@flask_app.route("/health")
def health():
    return "OK"

def run_flask():
    port = int(os.environ.get("PORT", 5000))
    flask_app.run(host="0.0.0.0", port=port)

# ========= التشغيل =========
if __name__ == "__main__":
    threading.Thread(target=lambda: asyncio.run(run_bot())).start()
    run_flask()