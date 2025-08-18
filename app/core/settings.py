from typing import List
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
	env: str = Field(default="local", alias="ENV")
	port: int = Field(default=8000, alias="PORT")
	cors_origins: List[str] = Field(default=["*"], alias="CORS_ORIGINS")
	api_prefix: str = Field(default="/api/v1", alias="API_PREFIX")

	class Config:
		env_file = ".env"
		case_sensitive = False


settings = Settings()

from typing import List
from pydantic import Field
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    env: str = Field(default="local", alias="ENV")
    port: int = Field(default=8000, alias="PORT")
    cors_origins: List[str] = Field(default=["*"], alias="CORS_ORIGINS")
    api_prefix: str = Field(default="/api/v1", alias="API_PREFIX")

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
