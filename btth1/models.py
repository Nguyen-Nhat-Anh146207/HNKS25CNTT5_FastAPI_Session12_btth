from database import Base 
from sqlalchemy import Column, Integer, String

class DocumentModel(Base):
    __tablename__ = "learning_document"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(100), nullable=False)
    subject = Column(String(100), nullable=False)
    document_type = Column(String(100), nullable=False)
    file_url = Column(String(100), nullable=False)