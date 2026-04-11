from enum import Enum


class UserRole(str, Enum):
    user = 'user'
    manager = 'manager'
    admin = 'admin'


class TourCategory(str, Enum):
    beach = 'beach'
    excursion = 'excursion'
    adventure = 'adventure'
    family = 'family'
    premium = 'premium'
    pilgrimage = 'pilgrimage'
    wellness = 'wellness'
    business = 'business'


class TourType(str, Enum):
    local = 'local'
    international = 'international'


class BookingStatus(str, Enum):
    pending = 'pending'
    confirmed = 'confirmed'
    cancelled = 'cancelled'
    completed = 'completed'


class PaymentStatus(str, Enum):
    unpaid = 'unpaid'
    paid = 'paid'
    refunded = 'refunded'


class PaymentProvider(str, Enum):
    mock = 'mock'


class PaymentRecordStatus(str, Enum):
    initiated = 'initiated'
    success = 'success'
    failed = 'failed'
