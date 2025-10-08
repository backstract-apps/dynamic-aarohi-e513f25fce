from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class ServiceProviders(Base):
    __tablename__ = 'service_providers'
    service_provider_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    contact_details = Column(String, primary_key=False )


class Clients(Base):
    __tablename__ = 'clients'
    client_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    contact_information = Column(String, primary_key=False )


class Services(Base):
    __tablename__ = 'services'
    service_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    duration = Column(Integer, primary_key=False )
    price = Column(Float, primary_key=False )


class Appointments(Base):
    __tablename__ = 'appointments'
    appointment_id = Column(Integer, primary_key=True, autoincrement=True )
    client_id = Column(Integer, primary_key=False )
    service_provider_id = Column(Integer, primary_key=False )
    service_id = Column(Integer, primary_key=False )
    appointment_datetime = Column(String, primary_key=False )


class AvailabilitySlots(Base):
    __tablename__ = 'availability_slots'
    availability_slot_id = Column(Integer, primary_key=True, autoincrement=True )
    service_provider_id = Column(Integer, primary_key=False )
    start_time = Column(String, primary_key=False )
    end_time = Column(String, primary_key=False )
    day_of_week = Column(String, primary_key=False )


