from aiogram import Bot
import config


bot = Bot(token=config.BOT_TOKEN)


async def notify_admin(text: str):
    """Отправляет сообщение админу"""
    await bot.send_message(config.ADMIN_ID, text)