from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base
import datetime
import config

Base = declarative_base()
engine = create_engine(config.SQLALCHEMY_DATABASE_URI, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine)

class QueryLog(Base):
    __tablename__ = "query_logs"
    id = Column(Integer, primary_key=True)
    case_type = Column(String(64))
    case_number = Column(String(64))
    year = Column(String(8))
    court = Column(String(128))
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    raw_response = Column(Text)
    parsed_json = Column(Text)  # store JSON string of parsed results
    status = Column(String(64))  # ok / error / not_found

def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()
    print("DB initialized")
