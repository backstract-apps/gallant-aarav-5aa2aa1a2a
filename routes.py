from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/people/id/')
async def get_people_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_people_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/people/')
async def get_people(db: Session = Depends(get_db)):
    try:
        return await service.get_people(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/people/')
async def post_people(raw_data: schemas.PostPeople, db: Session = Depends(get_db)):
    try:
        return await service.post_people(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/people/id/')
async def delete_people_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_people_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/people/id/')
async def put_people_id(raw_data: schemas.PutPeopleId, db: Session = Depends(get_db)):
    try:
        return await service.put_people_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/document')
async def post_document(file_upload: UploadFile, db: Session = Depends(get_db)):
    try:
        return await service.post_document(db, file_upload)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

