import os
from dotenv import load_dotenv

from pathlib import Path
env_path = Path(".") / ".env"
load_dotenv(dotenv_path=env_path)   



class Setting:
    PROJECT_NAME: str = "FastAPI Demo"
    VERSION: str = "0.1.0"

    POSTGRESQL_PASSWORD: str = os.getenv("POSTGRESQL_PASSWORD")
    POSTGRESQL_USER: str = os.getenv("POSTGRESQL_USER")
    POSTGRESQL_SERVER: str = os.getenv("POSTGRESQL_SERVER")
    POSTGRESQL_PORT: int = int(os.getenv("POSTGRESQL_PORT", 5432))
    POSTGRESQL_DB: str = os.getenv("POSTGRESQL_DB")

    DATABASE_URL: str = f"postgresql://{POSTGRESQL_USER}:{POSTGRESQL_PASSWORD}@{POSTGRESQL_SERVER}:{POSTGRESQL_PORT}/{POSTGRESQL_DB}"

    SECRET_KEY: str = os.getenv("SECRET_KEY")
    ALGORITHM: str = os.getenv("ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

    

setting = Setting