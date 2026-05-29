from sqlmodel import Session, SQLModel, create_engine

DATABASE_URL = "sqlite:///./flowdesk.db"

engine = create_engine(DATABASE_URL, echo=False)


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)


def get_session() -> Session:
    return Session(engine)
