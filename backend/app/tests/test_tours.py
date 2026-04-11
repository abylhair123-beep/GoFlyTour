from datetime import date, timedelta
from decimal import Decimal

from app.core.enums import TourCategory, TourType
from app.tests.conftest import TestingSessionLocal
from app.tours.models import Tour


def test_get_tours_list(client):
    db = TestingSessionLocal()
    db.add(
        Tour(
            title='Summer Tour',
            slug='summer-tour',
            short_description='Short desc for summer tour package.',
            full_description='Full description for summer tour package with itinerary.',
            country='Turkey',
            city='Antalya',
            category=TourCategory.beach,
            tour_type=TourType.international,
            duration_days=7,
            price=Decimal('1000.00'),
            old_price=Decimal('1200.00'),
            currency='USD',
            seats_total=20,
            seats_available=20,
            departure_date=date.today() + timedelta(days=20),
            return_date=date.today() + timedelta(days=27),
            hotel_name='Blue Sea',
            hotel_stars=5,
            meal_type='all inclusive',
            transfer_included=True,
            visa_required=False,
            cover_image='https://picsum.photos/640/360',
        )
    )
    db.commit()
    db.close()

    r = client.get('/api/v1/tours')
    assert r.status_code == 200
    assert len(r.json()) >= 1
