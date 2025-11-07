from typing import Optional
from sqlmodel import Field, SQLModel

from myapp.utils.database import BaseSoftDeleteModel


class User(BaseSoftDeleteModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(index=True, nullable=False, unique=True)
    password: Optional[str] = Field(default=None, nullable=True)

    oauth_provider: Optional[str] = Field(default=None, index=True)
    oauth_id: Optional[str] = Field(default=None, index=True, unique=True)
