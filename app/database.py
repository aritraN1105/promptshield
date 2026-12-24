from datetime import datetime, timezone
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///promptshield.db")
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Check(Base):
    __tablename__ = "checks"
    id = Column(Integer, primary_key=True)
    score = Column(Integer)
    decision = Column(String)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

Base.metadata.create_all(engine)