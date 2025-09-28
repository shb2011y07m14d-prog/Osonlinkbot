import os
from aiogram import Bot, Dispatcher, executor, types
import yt_dlp

TOKEN = os.getenv("TOKEN")  # Railway Variables dan token oladi

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler()
async def download_video(message: types.Message):
    url = message.text.strip()
    await message.answer("⏳ Yuklanmoqda...")

    ydl_opts = {
        'outtmpl': 'video.%(ext)s',
        'format': 'mp4'
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        with open(filename, 'rb') as video:
            await message.answer_video(video)

        os.remove(filename)  # yuklangan faylni o‘chirib tashlaydi
    except Exception as e:
        await message.answer(f"❌ Xatolik: {e}")

if __name__ == "__main__":
    executor.start_polling(dp)
