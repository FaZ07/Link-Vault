from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker


class Base(DeclarativeBase):
    pass


class Link(Base):
    __tablename__ = "links"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, nullable=False)
    title = Column(String, default="")
    description = Column(String, default="")
    favicon = Column(String, default="")
    tags = Column(String, default="")       # comma-separated
    embedding = Column(Text, default="")    # JSON float array
    created_at = Column(DateTime, default=datetime.utcnow)


engine = create_engine("sqlite:///linkvault.db", connect_args={"check_same_thread": False})
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
