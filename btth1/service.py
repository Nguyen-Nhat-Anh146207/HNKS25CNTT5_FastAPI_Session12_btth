from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from database import handle_db
from models import DocumentModel
from schemas import DocumentCreate


def get_all_documents(db: Session = Depends(handle_db)):
    documents = db.query(DocumentModel).all()

    return {
        "message": "Get all documents successfully",
        "data": documents
    }

def create_document(document: DocumentCreate, db: Session = Depends(handle_db)):
    new_document = DocumentModel(
        title=document.title,
        subject=document.subject,
        document_type=document.document_type,
        file_url=document.file_url
    )

    db.add(new_document)
    db.commit()
    db.refresh(new_document)

    return {
        "message": "Document created successfully",
        "data": {
            "id": new_document.id,
            "title": new_document.title,
            "subject": new_document.subject,
            "document_type": new_document.document_type,
            "file_url": new_document.file_url
        }
    }


def delete_document(document_id: int, db: Session = Depends(handle_db)):
    document = db.query(DocumentModel).filter( DocumentModel.id == document_id).first()

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    db.delete(document)
    db.commit()

    return False