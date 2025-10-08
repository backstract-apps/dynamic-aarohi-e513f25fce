from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ServiceProviders(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None


class ReadServiceProviders(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None
    class Config:
        from_attributes = True


class Clients(BaseModel):
    name: Optional[str]=None
    contact_information: Optional[str]=None


class ReadClients(BaseModel):
    name: Optional[str]=None
    contact_information: Optional[str]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    name: Optional[str]=None
    duration: Optional[int]=None
    price: Optional[float]=None


class ReadServices(BaseModel):
    name: Optional[str]=None
    duration: Optional[int]=None
    price: Optional[float]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    client_id: Optional[int]=None
    service_provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None


class ReadAppointments(BaseModel):
    client_id: Optional[int]=None
    service_provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None
    class Config:
        from_attributes = True


class AvailabilitySlots(BaseModel):
    service_provider_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    day_of_week: Optional[str]=None


class ReadAvailabilitySlots(BaseModel):
    service_provider_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    day_of_week: Optional[str]=None
    class Config:
        from_attributes = True




class PostServiceProviders(BaseModel):
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PutServiceProvidersServiceProviderId(BaseModel):
    service_provider_id: Optional[int]=None
    name: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostClients(BaseModel):
    name: Optional[str]=None
    contact_information: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsAppointmentId(BaseModel):
    appointment_id: Optional[int]=None
    client_id: Optional[int]=None
    service_provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsClientId(BaseModel):
    client_id: Optional[int]=None
    name: Optional[str]=None
    contact_information: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    name: Optional[str]=None
    duration: Optional[int]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicesServiceId(BaseModel):
    service_id: Optional[int]=None
    name: Optional[str]=None
    duration: Optional[int]=None
    price: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    client_id: Optional[int]=None
    service_provider_id: Optional[int]=None
    service_id: Optional[int]=None
    appointment_datetime: Optional[str]=None

    class Config:
        from_attributes = True



class PostAvailabilitySlots(BaseModel):
    service_provider_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    day_of_week: Optional[str]=None

    class Config:
        from_attributes = True



class PutAvailabilitySlotsAvailabilitySlotId(BaseModel):
    availability_slot_id: Optional[int]=None
    service_provider_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    day_of_week: Optional[str]=None

    class Config:
        from_attributes = True

