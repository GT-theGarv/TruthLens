import os
from dotenv import load_dotenv
from sqlalchemy import String, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy_utils import create_database, database_exists
from model import userdto,createuserdto

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
class Base(DeclarativeBase):
    pass
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    password_hash: Mapped[str] = mapped_column(Text)
if __name__ == "__main__":
    if not DATABASE_URL:
        raise RuntimeError("Set DATABASE_URL in your .env file.")
    if not database_exists(DATABASE_URL):
        create_database(DATABASE_URL)
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(bind=engine)
