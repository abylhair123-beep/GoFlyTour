from datetime import date, timedelta
from decimal import Decimal
import random

from sqlalchemy import select

from app.core.enums import BookingStatus, TourCategory, TourType, UserRole
from app.core.security import hash_password
from app.database import SessionLocal
from app.bookings.models import Booking
from app.favorites.models import Favorite
from app.reviews.models import Review
from app.tours.models import Tour
from app.users.models import User


random.seed(42)


def run_seed() -> None:
    db = SessionLocal()
    try:
        if db.scalar(select(User.id).limit(1)):
            return
        users = [
            User(first_name='Admin', last_name='Root', email='admin@gofly.local', phone='+10000000001', hashed_password=hash_password('Admin123!'), role=UserRole.admin),
            User(first_name='Manager', last_name='One', email='manager@gofly.local', phone='+10000000002', hashed_password=hash_password('Manager123!'), role=UserRole.manager),
            User(first_name='John', last_name='Doe', email='john@gofly.local', phone='+10000000003', hashed_password=hash_password('User12345')),
            User(first_name='Jane', last_name='Doe', email='jane@gofly.local', phone='+10000000004', hashed_password=hash_password('User12345')),
            User(first_name='Alex', last_name='Smith', email='alex@gofly.local', phone='+10000000005', hashed_password=hash_password('User12345')),
        ]
        db.add_all(users)
        db.commit()

        tours: list[Tour] = []
        categories = list(TourCategory)
        for i in range(1, 13):
            departure = date.today() + timedelta(days=10 * i)
            tours.append(
                Tour(
                    title=f'Tour {i} to City {i}',
                    slug=f'tour-{i}-city-{i}',
                    short_description='Great trip package for your vacation.',
                    full_description='Detailed itinerary includes transfers, hotel stay, and guided experiences.',
                    country='Turkey' if i % 2 else 'Georgia',
                    city=f'City {i}',
                    category=categories[i % len(categories)],
                    tour_type=TourType.international if i % 2 else TourType.local,
                    duration_days=3 + i % 7,
                    price=Decimal('250.00') + Decimal(i * 35),
                    old_price=Decimal('320.00') + Decimal(i * 35),
                    currency='USD',
                    seats_total=30,
                    seats_available=30,
                    departure_date=departure,
                    return_date=departure + timedelta(days=5),
                    hotel_name=f'Hotel {i}',
                    hotel_stars=4,
                    meal_type='all inclusive',
                    transfer_included=True,
                    visa_required=False,
                    cover_image='https://picsum.photos/640/360',
                    rating_avg=Decimal('0'),
                )
            )
        db.add_all(tours)
        db.commit()

        bookings = [
            Booking(user_id=3, tour_id=1, persons_count=2, total_price=Decimal('570.00'), status=BookingStatus.confirmed),
            Booking(user_id=4, tour_id=2, persons_count=1, total_price=Decimal('320.00'), status=BookingStatus.pending),
            Booking(user_id=5, tour_id=3, persons_count=3, total_price=Decimal('1035.00'), status=BookingStatus.completed),
        ]
        tours[0].seats_available -= 2
        tours[1].seats_available -= 1
        tours[2].seats_available -= 3
        db.add_all(bookings)
        db.commit()

        reviews = [
            Review(user_id=3, tour_id=1, rating=5, text='Amazing organization and comfort.'),
            Review(user_id=5, tour_id=3, rating=4, text='Good route and friendly staff.'),
        ]
        favorites = [Favorite(user_id=3, tour_id=2), Favorite(user_id=4, tour_id=1)]
        db.add_all(reviews + favorites)
        db.commit()
    finally:
        db.close()


if __name__ == '__main__':
    run_seed()
