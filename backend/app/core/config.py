from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    aap_name: str = "tripleloop"
    environment: str = "development"
    debug: bool = True
    database_url:str
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
@lru_cache()    
def get_settings() -> Settings:
    return Settings()

