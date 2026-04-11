from datetime import date, timedelta
from decimal import Decimal

from app.core.enums import TourCategory, TourType
from app.tests.conftest import TestingSessionLocal
from app.tours.models import Tour


def _auth(client):
    client.post('/api/v1/auth/register', json={
        'first_name': 'Book', 'last_name': 'User', 'email': 'book@example.com', 'phone': '+12345670001', 'password': 'Password123'
    })
    token = client.post('/api/v1/auth/login', json={'email': 'book@example.com', 'password': 'Password123'}).json()['access_token']
    return {'Authorization': f'Bearer {token}'}


def test_create_booking(client):
    db = TestingSessionLocal()
    tour = Tour(
        title='Book Tour', slug='book-tour', short_description='Desc xxxxxxx',
        full_description='Long description long enough to pass validation.',
        country='Georgia', city='Tbilisi', category=TourCategory.excursion, tour_type=TourType.local,
        duration_days=4, price=Decimal('400.00'), old_price=Decimal('500.00'), currency='USD',
        seats_total=10, seats_available=10, departure_date=date.today()+timedelta(days=5),
        return_date=date.today()+timedelta(days=9), hotel_name='Inn', hotel_stars=4,
        meal_type='breakfast', transfer_included=True, visa_required=False, cover_image='https://picsum.photos/640/360'
    )
    db.add(tour); db.commit(); db.refresh(tour); db.close()
    headers = _auth(client)
    r = client.post('/api/v1/bookings', json={'tour_id': tour.id, 'persons_count': 2}, headers=headers)
    assert r.status_code == 200
    assert r.json()['persons_count'] == 2
