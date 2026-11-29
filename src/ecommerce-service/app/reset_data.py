from sqlalchemy import text

from app import models  # noqa: F401
from app.database import Base, SessionLocal, engine
from app.seed import seed_demo_data


def reset_data() -> None:
    with engine.begin() as connection:
        connection.execute(text("DROP SCHEMA public CASCADE"))
        connection.execute(text("CREATE SCHEMA public"))
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        seed_demo_data(db)


if __name__ == "__main__":
    reset_data()
    print("E-commerce service data reset completed.")
