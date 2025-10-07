from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
import uuid
async def get_people_id(db: Session, id: int):


    query = db.query(models.People)
    query = query.filter(
        
        and_(
            models.People.id ==id
        )
    )

    people_one = query.first()

    people_one =  (
        people_one.to_dict() if hasattr(people_one, "to_dict") else vars(people_one)
        ) if people_one else people_one




    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
    "people_one": people_one
}
    }
    return res

async def get_people(db: Session):


    query = db.query(models.People)







    people_all = query.all()
    people_all = [new_data.to_dict() for new_data in people_all] if people_all else people_all


    people_all[0]["name"]: str = 'sfdsf-82886002-a1c4-45d7-b117-b2985b49fbc7'



    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
    "people_all": people_all
}
    }
    return res

async def post_people(db: Session, raw_data: schemas.PostPeople):
    name:str = raw_data.name
    email:str = raw_data.email
    address:str = raw_data.address


    record_to_be_added = {'name': name, 'email': email, 'address': address}
    new_people = models.People(**record_to_be_added)
    db.add(new_people)
    db.commit()
    db.refresh(new_people)
    people_inserted_record = new_people.to_dict()



    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
    "people_inserted_record": people_inserted_record
}
    }
    return res

async def delete_people_id(db: Session, id: int):



    query = db.query(models.People)
    query = query.filter(
        
        and_(
            models.People.id ==id
        )
    )

    record_to_delete = query.first()
    if record_to_delete:
       db.delete(record_to_delete)
       db.commit()
       people_deleted = record_to_delete.to_dict()
    else:
       people_deleted = record_to_delete


    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
    "people_deleted": people_deleted
}
    }
    return res

async def put_people_id(db: Session, raw_data: schemas.PutPeopleId):
    id:int = raw_data.id
    name:str = raw_data.name
    email:str = raw_data.email
    address:str = raw_data.address




    query = db.query(models.People)
    query = query.filter(
        
        and_(
            models.People.id ==id
        )
    )
    people_edited_record = query.first()

    if people_edited_record:
        for key, value in {'id': id, 'name': name, 'email': email, 'address': address}.items():
            setattr(people_edited_record, key, value)

        db.commit()
        db.refresh(people_edited_record)

        people_edited_record = people_edited_record.to_dict() if hasattr(people_edited_record, 'to_dict') else vars(people_edited_record)


    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
    "people_edited_record": people_edited_record
}
    }
    return res

async def post_document(db: Session, file_upload: UploadFile):

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {}
    }
    return res

