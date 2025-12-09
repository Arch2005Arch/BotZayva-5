import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.filters import CommandStart

import config
from keyboards import main_kb
from handlers.form_handlers import router as form_router




async def start_handler(message: Message):
    await message.answer(
        "Привет! 👋\nНажмите кнопку ниже чтобы оставить заявку.",
        reply_markup=main_kb
)

async def main():
    bot = Bot(token=config.BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())

# Регистрация команд
    dp.message.register(start_handler, CommandStart())

# Подключение роутеров
    dp.include_router(form_router)

    try:
        print("Бот запущен...")
        await dp.start_polling(bot)

    except asyncio.CancelledError:
        # тихо закрываем без ошибок
        pass

    finally:
        print("Бот остановлен.")
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Выключение")