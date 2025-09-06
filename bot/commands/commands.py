from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message


router = Router()
@router.message(Command("start"))
async def start_bot(message: Message) -> None:
    await message.answer("bot started")