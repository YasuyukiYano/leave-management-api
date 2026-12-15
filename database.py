from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import Session


# database.pyと同じフォルダにDBファイルを作成する
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "leave_management.db"

# SQLiteデータベースに接続するEngineを作成する
engine = create_engine(f"sqlite:///{DATABASE_PATH}")


def get_session():
    with Session(engine) as session:
        yield session