from pydantic_settings import BaseSettings,SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "FastAPI Product API"
    api_version: str = "0.0.1"
    database_host:str
    database_port:int
    database_name:str
    database_user:str
    database_password:str
    prefix:str

    def database_url(self)->str:
        return f"postgresql+psycopg2://{self.database_user}:{self.database_password}@{self.database_host}:{self.database_port}/{self.database_name}"

    model_config = SettingsConfigDict(env_file=".env",env_file_encoding="utf-8")

settings = Settings()