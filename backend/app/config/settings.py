import os
from functools import lru_cache
from typing import List

from pydantic import BaseModel


class Settings(BaseModel):
    allowed_origins: List[str]
    max_file_size_mb: int


@lru_cache
def get_settings() -> Settings:
    origins = os.getenv("ALLOWED_ORIGINS", "*")
    max_file_size_mb = int(os.getenv("MAX_FILE_SIZE_MB", "6"))

    if origins.strip() == "*":
        allowed_origins = ["*"]
    else:
        allowed_origins = [origin.strip() for origin in origins.split(",") if origin.strip()]

    return Settings(allowed_origins=allowed_origins, max_file_size_mb=max_file_size_mb)
