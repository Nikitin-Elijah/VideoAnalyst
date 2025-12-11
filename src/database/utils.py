import asyncio
import re

from sqlalchemy import text
from loguru import logger

from src.database.database import async_session_maker


def validate_sql_query(sql_query: str) -> bool:
    sql_upper = sql_query.strip().upper()

    forbidden_keywords = [
        "INSERT", "UPDATE", "DELETE", "DROP", "CREATE"
    ]

    if not sql_upper.startswith("SELECT"):
        return False

    for keyword in forbidden_keywords:
        if keyword in sql_upper:
            pattern = r'\b' + keyword + r'\b'
            if re.search(pattern, sql_upper):
                return False

    return True


async def execute_sql(sql_query: str):
    async with async_session_maker() as session:
        try:
            if sql_query.startswith("ERROR:"):
                return None
            if not validate_sql_query(sql_query):
                return None
            result = await session.scalar(text(sql_query))
            return result
        except Exception as e:
            logger.error(f"Ошибка выполнения SQL: {e}")
            return None


if __name__ == "__main__":
    result = asyncio.run(execute_sql("SELECT COUNT(*) FROM videos"))
    print(result)
