from aiogram import Router
from .commands import router as default_commands

main_commands_router = Router()
main_commands_router.include_routers(
    default_commands
)