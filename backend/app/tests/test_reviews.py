from datetime import date, timedelta
from decimal import Decimal

from app.bookings.models import Booking
from app.core.enums import BookingStatus, TourCategory, TourType
from app.tests.conftest import TestingSessionLocal
from app.tours.models import Tour


def test_create_review(client):
    client.post('/api/v1/auth/register', json={
        'first_name': 'Rev', 'last_name': 'User', 'email': 'review@example.com', 'phone': '+12345670002', 'password': 'Password123'
    })
    login = client.post('/api/v1/auth/login', json={'email': 'review@example.com', 'password': 'Password123'})
    token = login.json()['access_token']
    user = client.get('/api/v1/auth/me', headers={'Authorization': f'Bearer {token}'}).json()

    db = TestingSessionLocal()
    tour = Tour(
        title='Review Tour', slug='review-tour', short_description='Desc xxxxxxx',
        full_description='Long description long enough to pass validation.', country='Turkey', city='Istanbul',
        category=TourCategory.family, tour_type=TourType.international, duration_days=5,
        price=Decimal('600.00'), old_price=Decimal('700.00'), currency='USD', seats_total=10, seats_available=8,
        departure_date=date.today()+timedelta(days=8), return_date=date.today()+timedelta(days=13), hotel_name='Hotel', hotel_stars=5,
        meal_type='all inclusive', transfer_included=True, visa_required=False, cover_image='https://picsum.photos/640/360'
    )
    db.add(tour); db.commit(); db.refresh(tour)
    db.add(Booking(user_id=user['id'], tour_id=tour.id, persons_count=1, total_price=Decimal('600.00'), status=BookingStatus.confirmed))
    db.commit(); db.close()

    r = client.post('/api/v1/reviews', json={'tour_id': tour.id, 'rating': 5, 'text': 'Excellent!'}, headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200
