import os
from urllib.parse import quote_plus

from dotenv import load_dotenv


load_dotenv()


class Settings:
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: str = os.getenv("DB_PORT", "3307")
    DB_USER: str = os.getenv("DB_USER", "root")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
    DB_NAME: str = os.getenv("DB_NAME", "foto_estudio_db")

    @property
    def database_url(self) -> str:
        usuario = quote_plus(self.DB_USER)
        password = quote_plus(self.DB_PASSWORD)
        auth = f"{usuario}:{password}" if password else usuario
        return (
            f"mysql+pymysql://{auth}@{self.DB_HOST}:{self.DB_PORT}/"
            f"{self.DB_NAME}?charset=utf8mb4"
        )


settings = Settings()
