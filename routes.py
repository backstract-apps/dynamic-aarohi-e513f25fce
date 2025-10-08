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

@router.get('/service_providers/')
async def get_service_providers(db: Session = Depends(get_db)):
    try:
        return await service.get_service_providers(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/service_providers/')
async def post_service_providers(raw_data: schemas.PostServiceProviders, db: Session = Depends(get_db)):
    try:
        return await service.post_service_providers(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/service_providers/service_provider_id/')
async def put_service_providers_service_provider_id(raw_data: schemas.PutServiceProvidersServiceProviderId, db: Session = Depends(get_db)):
    try:
        return await service.put_service_providers_service_provider_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/clients/')
async def get_clients(db: Session = Depends(get_db)):
    try:
        return await service.get_clients(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/clients/client_id/')
async def get_clients_client_id(client_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_clients_client_id(db, client_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/clients/')
async def post_clients(raw_data: schemas.PostClients, db: Session = Depends(get_db)):
    try:
        return await service.post_clients(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/services/')
async def get_services(db: Session = Depends(get_db)):
    try:
        return await service.get_services(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/appointments/appointment_id/')
async def put_appointments_appointment_id(raw_data: schemas.PutAppointmentsAppointmentId, db: Session = Depends(get_db)):
    try:
        return await service.put_appointments_appointment_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/clients/client_id/')
async def put_clients_client_id(raw_data: schemas.PutClientsClientId, db: Session = Depends(get_db)):
    try:
        return await service.put_clients_client_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/clients/client_id/')
async def delete_clients_client_id(client_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_clients_client_id(db, client_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/services/service_id/')
async def get_services_service_id(service_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_services_service_id(db, service_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/services/')
async def post_services(raw_data: schemas.PostServices, db: Session = Depends(get_db)):
    try:
        return await service.post_services(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/services/service_id/')
async def put_services_service_id(raw_data: schemas.PutServicesServiceId, db: Session = Depends(get_db)):
    try:
        return await service.put_services_service_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/services/service_id/')
async def delete_services_service_id(service_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_services_service_id(db, service_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/appointments/')
async def post_appointments(raw_data: schemas.PostAppointments, db: Session = Depends(get_db)):
    try:
        return await service.post_appointments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/appointments/')
async def get_appointments(db: Session = Depends(get_db)):
    try:
        return await service.get_appointments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/appointments/appointment_id/')
async def get_appointments_appointment_id(appointment_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_appointments_appointment_id(db, appointment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/appointments/appointment_id/')
async def delete_appointments_appointment_id(appointment_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_appointments_appointment_id(db, appointment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/availability_slots/')
async def get_availability_slots(db: Session = Depends(get_db)):
    try:
        return await service.get_availability_slots(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/availability_slots/availability_slot_id/')
async def get_availability_slots_availability_slot_id(availability_slot_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_availability_slots_availability_slot_id(db, availability_slot_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/availability_slots/')
async def post_availability_slots(raw_data: schemas.PostAvailabilitySlots, db: Session = Depends(get_db)):
    try:
        return await service.post_availability_slots(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/availability_slots/availability_slot_id/')
async def put_availability_slots_availability_slot_id(raw_data: schemas.PutAvailabilitySlotsAvailabilitySlotId, db: Session = Depends(get_db)):
    try:
        return await service.put_availability_slots_availability_slot_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/availability_slots/availability_slot_id/')
async def delete_availability_slots_availability_slot_id(availability_slot_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_availability_slots_availability_slot_id(db, availability_slot_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/service_providers/service_provider_id/')
async def delete_service_providers_service_provider_id(service_provider_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_service_providers_service_provider_id(db, service_provider_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/service_providers/service_provider_id/')
async def get_service_providers_service_provider_id(service_provider_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_service_providers_service_provider_id(db, service_provider_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

