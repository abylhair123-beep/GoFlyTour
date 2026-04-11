from datetime import date, timedelta
from decimal import Decimal

from app.core.enums import TourCategory, TourType
from app.tests.conftest import TestingSessionLocal
from app.tours.models import Tour


def test_favorite_add_remove(client):
    client.post('/api/v1/auth/register', json={
        'first_name': 'Fav', 'last_name': 'User', 'email': 'fav@example.com', 'phone': '+12345670003', 'password': 'Password123'
    })
    token = client.post('/api/v1/auth/login', json={'email': 'fav@example.com', 'password': 'Password123'}).json()['access_token']

    db = TestingSessionLocal()
    tour = Tour(
        title='Favorite Tour', slug='favorite-tour', short_description='Desc xxxxxxx',
        full_description='Long description long enough to pass validation.', country='Georgia', city='Batumi',
        category=TourCategory.beach, tour_type=TourType.local, duration_days=3,
        price=Decimal('300.00'), old_price=Decimal('340.00'), currency='USD', seats_total=5, seats_available=5,
        departure_date=date.today()+timedelta(days=6), return_date=date.today()+timedelta(days=9), hotel_name='Sea',
        hotel_stars=4, meal_type='breakfast', transfer_included=True, visa_required=False, cover_image='https://picsum.photos/640/360'
    )
    db.add(tour); db.commit(); db.refresh(tour); db.close()

    headers = {'Authorization': f'Bearer {token}'}
    add = client.post(f'/api/v1/favorites/{tour.id}', headers=headers)
    assert add.status_code == 200
    delete = client.delete(f'/api/v1/favorites/{tour.id}', headers=headers)
    assert delete.status_code == 200
