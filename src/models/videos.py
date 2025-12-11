from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base_model import BaseModel

class VideoModel(BaseModel):
    __tablename__ = 'videos'

    id: Mapped[str] = mapped_column(primary_key=True)
    creator_id: Mapped[str] = mapped_column()
    video_created_at: Mapped[datetime] = mapped_column(nullable=False)
    views_count: Mapped[int] = mapped_column()
    likes_count: Mapped[int] = mapped_column()
    comments_count: Mapped[int] = mapped_column()
    reports_count: Mapped[int] = mapped_column()
    created_at: Mapped[datetime] = mapped_column()
    updated_at: Mapped[datetime] = mapped_column()

    # snapshots: Mapped[list["VideoSnapshotsModel"]] = relationship(
    #     "VideoSnapshotsModel",
    #     back_populates='video',
    #     uselist=True,
    #     cascade="all, delete-orphan"
    # )