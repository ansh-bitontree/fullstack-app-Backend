from sqlalchemy import Column, Integer, String, Date
from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    address = Column(String(255), nullable=True)
    dob = Column(Date, nullable=False)
    gender = Column(String(20), nullable=True)
    hashed_password = Column(String(255), nullable=False)
