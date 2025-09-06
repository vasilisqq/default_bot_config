from aiogram import Bot, Dispatcher
from config import settings
import asyncio
from bot.commands import main_commands_router

async def main() -> None:
    bot = Bot(settings.BOT_TOKEN)
    dp = Dispatcher()
    dp.include_routers(
        main_commands_router
    )
    await bot.delete_webhook(True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

