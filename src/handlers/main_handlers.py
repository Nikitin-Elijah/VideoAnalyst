from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from loguru import logger

from src.ai_client.ai_client import YandexAIClient
from src.config import YANDEX_CLOUD_FOLDER, YANDEX_CLOUD_API_KEY, INSTRUCTIONS, YANDEX_CLOUD_MODEL
from src.database.utils import execute_sql

main_router = Router()


@main_router.message(Command("start"))
async def start(message: Message):
    try:
        await message.answer(
            "Добро пожаловать в бот видео анализатор! напиши свой первый аналитический запрос и получи ответ!"
        )
    except Exception as e:
        logger.error(e)



@main_router.message()
async def echo_handler(message: Message) -> None:
    try:
        ai_client = YandexAIClient(
            cloud_folder=YANDEX_CLOUD_FOLDER,
            cloud_model=YANDEX_CLOUD_MODEL,
            api_key=YANDEX_CLOUD_API_KEY,
            instructions=INSTRUCTIONS
        )
        response = ai_client.get_response(request=message.text)
        logger.info(f"Сформированный SQL запрос: {response}")
        result = await execute_sql(sql_query=response)
        if result is None:
            await message.answer("Сожалею, но я не могу выполнить этот запрос")
        else:
            await message.answer(str(result))
        logger.info(f"ID пользователя: {message.from_user.id}, Запрос: {message.text}, Ответ: {result}")
    except Exception as e:
        await message.answer("Произошла ошибка при обработке сообщения")
        logger.error(e)