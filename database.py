import os
import pathlib
import shutil
import tempfile
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


def get_database_url() -> str:
    env_url = os.environ.get("DATABASE_URL", "").strip()
    if env_url:
        if env_url.startswith("postgres://"):
            env_url = env_url.replace("postgres://", "postgresql://", 1)
        return env_url

    workspace_db = pathlib.Path(__file__).parent.resolve() / "beyooneek.db"
    try:
        # Check if local directory is writable
        with open(workspace_db, "a"):
            pass
        return f"sqlite:///{workspace_db.as_posix()}"
    except (PermissionError, OSError):
        temp_dir = pathlib.Path(tempfile.gettempdir()) / "beyooneek_ott"
        temp_dir.mkdir(parents=True, exist_ok=True)
        temp_db = temp_dir / "beyooneek.db"
        if workspace_db.exists() and not temp_db.exists():
            shutil.copy2(workspace_db, temp_db)
        return f"sqlite:///{temp_db.as_posix()}"


DATABASE_URL = get_database_url()

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
