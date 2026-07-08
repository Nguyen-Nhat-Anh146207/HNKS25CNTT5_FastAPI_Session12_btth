from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/learning_document_management"

# tạo 1 engine: cấu hình kết nối toàn bộ sqlalchemy
engine= create_engine(SQLALCHEMY_DATABASE_URL)

# tạo cấu hình 1 phiên xử lý api
SessionLocal = sessionmaker(autoflush=False, autocommit= False, bind= engine)

# tạo Base: để cấu hình các table trong database
Base = declarative_base()

# tạo hàm kết nối database

def handle_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()