from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable
from sqlalchemy import Column, DateTime

from app.core.db import Base


class User(SQLAlchemyBaseUserTable[int], Base):
    birthdate = Column(DateTime)
