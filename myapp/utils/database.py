import importlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Annotated, Optional
from fastapi import Depends
from sqlmodel import Field, SQLModel, Session, create_engine

from myapp.config import settings

connect_args = {}

database_url = (
    f"{settings.db.scheme}://{settings.db.user}:"
    f"{settings.db.password.get_secret_value()}@{settings.db.host}:"
    f"{settings.db.port}/{settings.db.name}"
)
engine = create_engine(database_url, connect_args=connect_args)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


def import_all_models(root_path: Path):
    for subdir in root_path.rglob("models.py"):
        module_rel = subdir.relative_to(root_path.parent).with_suffix("")
        module_name = ".".join(module_rel.parts)
        print(module_name)
        importlib.import_module(module_name)


class BaseSoftDeleteModel(SQLModel):
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    deleted_at: Optional[datetime] = None
