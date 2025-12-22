from pydantic import BaseModel, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class RunConfig(BaseModel):
    port: int = 8000
    host: str = "127.0.0.1"

class DataBaseConfig(BaseModel):
    url: PostgresDsn = 'postgresql+asyncpg://postgres:Q3e1w2r6y4t5@localhost:5432/uav_database'
    echo: bool = False
    echo_pool: bool = False
    max_overflow: int = 10
    pool_size: int = 50

class Auth(BaseModel):
    SECRET_KEY: str = 'your_super_secret_key_change_this_in_production'
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRE: int = 60
class Settings(BaseSettings):
 
    run: RunConfig = RunConfig()
    db: DataBaseConfig = DataBaseConfig()
    auth: Auth = Auth()

settings = Settings()