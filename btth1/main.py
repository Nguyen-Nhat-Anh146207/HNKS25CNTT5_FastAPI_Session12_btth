from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import service
from database import engine, Base, handle_db

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/documents")
def get_documents(db: Session = Depends(handle_db)):
    return service.get_all_documents(db)


@app.post("/documents")
def create_document(document: crud.DocumentCreate, db: Session = Depends(handle_db)):
    return service.create_document(document, db)


@app.delete("/documents/{document_id}")
def delete_document(document_id: int, db: Session = Depends(handle_db)):
    return service.delete_document(document_id, db)