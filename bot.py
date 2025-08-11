# bot.py 💜💙
# 🇦🇿 Yalnız TikTok video endirən və videonu Telegram-da birbaşa oynadan bot 💜💙

import asyncio  # 💜
import os  # 💙
from pathlib import Path  # 💜
from yt_dlp import YoutubeDL  # 💙
from telegram import Update  # 💜
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes  # 💙

# 🔑 BotFather-dan aldığın tokeni bura yaz 💜💙
BOT_TOKEN = "8229806372:AAG0m-_mPDMI-0llj4f3__OBNtuW1_bCaUM"  # 💜💙

# 📂 Endirilmiş videoların saxlanacağı qovluq 💜💙
YUKLEME_QOVLUGU = Path("videolar")  # 💜
YUKLEME_QOVLUGU.mkdir(exist_ok=True)  # 💙

# ⚙️ yt-dlp parametrləri (ffmpeg tələb olunmur) 💜💙
YTDL_PARAMETRLER = {
    "outtmpl": str(YUKLEME_QOVLUGU / "%(title).200s.%(ext)s"),  # 💙
    "format": "mp4",  # yalnız mp4 formatında video 💜
    "noplaylist": True,  # 💙
    "quiet": True,  # 💜
    "merge_output_format": None  # 💙
}

# 📥 Video endirmə funksiyası 💜💙
def video_endir(url: str) -> str:
    with YoutubeDL(YTDL_PARAMETRLER) as ytdl:  # 💜
        melumat = ytdl.extract_info(url, download=True)  # 💙
        return ytdl.prepare_filename(melumat)  # 💜

# 🚀 /start komandası 💜💙
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salam! 👋💜💙\nMən yalnız TikTok videolarını endirirəm 💜💙\n"
        "Linki göndər və gözlə 📥💜"
    )

# ℹ️ /help komandası 💜💙
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💙 İstifadə qaydası:\n📌 TikTok video linkini göndər 💜\n"
        "Qeyd: Özəl (private) videolar endirilmir 🔒💙"
    )

# 💬 Mesaj gəldikdə işləyən funksiya 💜💙
async def mesaj_qebul(update: Update, context: ContextTypes.DEFAULT_TYPE):
    mesaj = (update.message.text or "").strip()  # 💙
    chat_id = update.effective_chat.id  # 💜

    # Link yoxlanışı 💜💙
    if "tiktok.com" not in mesaj:
        await update.message.reply_text("⚠️ Yalnız TikTok linki göndərə bilərsiniz 💜💙")
        return

    cavab = await update.message.reply_text("⏳ Video endirilir... 💜💙")

    loop = asyncio.get_running_loop()  # 💙
    try:
        fayl_yolu = await loop.run_in_executor(None, video_endir, mesaj)  # 💜
    except Exception as e:
        await cavab.edit_text(f"❌ Xəta baş verdi 💙💜\n{e}")
        return

    if os.path.exists(fayl_yolu):  # 💜
        fayl_olcusu = os.path.getsize(fayl_yolu) / (1024 * 1024)  # 💙
        await cavab.edit_text(f"✅ Video endirildi ({fayl_olcusu:.1f} MB) 💜💙. Göndərilir... 📤💙")
        try:
            with open(fayl_yolu, "rb") as f:  # 💜
                await context.bot.send_video(
                    chat_id=chat_id,  # 💜
                    video=f,  # 💙
                    filename=os.path.basename(fayl_yolu),  # 💜
                    supports_streaming=True  # Telegram-da birbaşa oynatma 💜💙
                )
            await cavab.edit_text("✅ Hazır! Video göndərildi 💜💙📺")
        except Exception as e:
            await cavab.edit_text(f"❌ Video göndərilmədi 💜💙\n{e}")
    else:
        await cavab.edit_text("❌ Fayl tapılmadı 💜💙")

# 🔧 Botun əsas hissəsi 💜💙
def main():
    bot = ApplicationBuilder().token(BOT_TOKEN).build()  # 💜

    bot.add_handler(CommandHandler("start", start))  # 💙
    bot.add_handler(CommandHandler("help", help_cmd))  # 💜
    bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, mesaj_qebul))  # 💙

    print("🚀 Bot işə düşdü... 💜💙")
    bot.run_polling()  # 💜

if __name__ == "__main__":
    main()  # 💙
