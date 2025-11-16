
from fastapi import APIRouter
from .db import db
from .schemas import Booking, Contact
from datetime import datetime

router = APIRouter()

@router.on_event('startup')
async def seed_courses():
    count = await db.courses.count_documents({})
    if count == 0:
        await db.courses.insert_many([
            {"title":"Beginners Course","duration_hours":12,"price":6000,"description":"Basics to independent driving"},
            {"title":"Automatic Car Training","duration_hours":8,"price":5000,"description":"For automatic transmission vehicles"},
            {"title":"Refresher Course","duration_hours":6,"price":2500,"description":"Brush up before test"}
        ])

@router.get('/courses')
async def list_courses():
    cursor = db.courses.find({})
    results = []
    async for doc in cursor:
        doc['id'] = str(doc['_id'])
        doc.pop('_id', None)
        results.append(doc)
    return results

@router.post('/bookings')
async def create_booking(b: Booking):
    payload = b.dict()
    payload['created_at'] = datetime.utcnow()
    res = await db.bookings.insert_one(payload)
    return {'id': str(res.inserted_id)}

@router.post('/contact')
async def send_contact(c: Contact):
    payload = c.dict()
    payload['created_at'] = datetime.utcnow()
    res = await db.contacts.insert_one(payload)
    return {'id': str(res.inserted_id)}
