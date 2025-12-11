import json
import asyncio
from datetime import datetime
from typing import Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from src.config import DATA_FILE_PATH
from src.database.database import async_session_maker
from src.models import VideoModel, VideoSnapshotModel
from loguru import logger


def parse_datetime_safe(dt_str: str) -> datetime:
    if dt_str.endswith("+00:00"):
        dt_str = dt_str[:-6]
    elif dt_str.endswith("Z"):
        dt_str = dt_str[:-1]

    if "." in dt_str:
        try:
            main_part, microsecond_part = dt_str.split(".")
            microsecond_part = microsecond_part.ljust(6, "0")[:6]
            dt_str = f"{main_part}.{microsecond_part}"
            return datetime.strptime(dt_str, "%Y-%m-%dT%H:%M:%S.%f")
        except ValueError:
            pass

    try:
        return datetime.strptime(dt_str, "%Y-%m-%dT%H:%M:%S")
    except ValueError:
        return datetime.fromisoformat(dt_str)


async def load_json_data(json_file_path: str) -> None:
    async with async_session_maker() as db_session:
        try:
            with open(json_file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            processed_count = 0
            skipped_count = 0
            for video_data in data["videos"]:
                try:
                    await create_new_video(video_data, db_session)
                    processed_count += 1

                    if processed_count % 20 == 0:
                        await db_session.commit()
                        logger.info(f"Обработано {processed_count} видео...")

                except Exception as e:
                    await db_session.rollback()
                    logger.error(f"Ошибка при обработке видео {video_data.get("id", "unknown")}: {str(e)[:200]}")
                    skipped_count += 1
                    continue

            await db_session.commit()
            logger.info(f"Обработка завершена. Успешно: {processed_count}, Пропущено: {skipped_count}")

        except Exception as e:
            await db_session.rollback()
            logger.error(f"Критическая ошибка: {e}")
            raise


async def create_new_video(video_data: Dict[str, Any], db_session: AsyncSession) -> None:
    video_id_str = video_data["id"]

    with db_session.no_autoflush:
        existing_video = await db_session.get(VideoModel, video_id_str)
        if existing_video:
            logger.info(f"Видео {video_id_str} уже существует, пропускаем...")
            return

    video_created_at = parse_datetime_safe(video_data["video_created_at"])
    created_at = parse_datetime_safe(video_data["created_at"])
    updated_at = parse_datetime_safe(video_data["updated_at"])

    video = VideoModel(
        id=video_id_str,
        creator_id=video_data["creator_id"],
        video_created_at=video_created_at,
        views_count=video_data.get("views_count", 0),
        likes_count=video_data.get("likes_count", 0),
        comments_count=video_data.get("comments_count", 0),
        reports_count=video_data.get("reports_count", 0),
        created_at=created_at,
        updated_at=updated_at
    )

    db_session.add(video)

    snapshots_added = 0
    for snapshot in video_data["snapshots"]:
        try:
            snapshot_id_str = snapshot["id"]
            snapshot_video_id_str = snapshot["video_id"]

            snapshot_created_at = parse_datetime_safe(snapshot["created_at"])
            snapshot_updated_at = parse_datetime_safe(snapshot["updated_at"])

            new_snapshot = VideoSnapshotModel(
                id=snapshot_id_str,
                video_id=snapshot_video_id_str,
                views_count=snapshot.get("views_count", 0),
                likes_count=snapshot.get("likes_count", 0),
                comments_count=snapshot.get("comments_count", 0),
                reports_count=snapshot.get("reports_count", 0),
                delta_views_count=snapshot.get("delta_views_count", 0),
                delta_likes_count=snapshot.get("delta_likes_count", 0),
                delta_comments_count=snapshot.get("delta_comments_count", 0),
                delta_reports_count=snapshot.get("delta_reports_count", 0),
                created_at=snapshot_created_at,
                updated_at=snapshot_updated_at
            )
            db_session.add(new_snapshot)
            snapshots_added += 1

        except Exception as e:
            logger.error(f"Ошибка при добавлении снапшота {snapshot.get("id", "unknown")}: {e}")
            continue

    logger.info(f"Добавлено видео {video_id_str} с {snapshots_added} снапшотами")


if __name__ == "__main__":
    asyncio.run(load_json_data(
        json_file_path=DATA_FILE_PATH
    ))