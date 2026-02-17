import asyncio
import os
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# На Render лучше брать токен из Environment Variables
# Если не хочешь настраивать переменные, можешь оставить свой токен строкой
API_TOKEN = os.getenv("BOT_TOKEN", "8491551619:AAGoITR_02jB5AAcPSC5_RAMEjNNtNoxP9Q")

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Напиши /map, и я пришлю карту тревог.")

@dp.message(Command("map"))
async def send_map(message: types.Message):
    status_msg = await message.answer("🔄 Генерирую карту через шлюз...")
    
    # Ссылка на карту
    site_url = "https://alerts.in.ua/alerts_map.png"
    # Обходной путь через Render-tron (сервис скриншотов)
    fake_url = f"https://render-tron.appspot.com/screenshot/{site_url}?cacheBypass={asyncio.get_event_loop().time()}"

    try:
        await message.answer_photo(
            photo=fake_url,
            caption="🗺 Карта тревог (обход блокировок IP)"
        )
        await status_msg.delete()
    except Exception as e:
        logging.error(f"Ошибка: {e}")
        await status_msg.edit_text("❌ Не удалось получить скриншот карты. Попробуй позже.")

async def main():
    print("Бот успешно запущен в облаке!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
