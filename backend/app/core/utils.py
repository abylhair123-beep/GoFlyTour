import logging
import re
from datetime import date

logger = logging.getLogger('goflytour')


def slugify(value: str) -> str:
    value = re.sub(r'[^a-zA-Z0-9\s-]', '', value).strip().lower()
    return re.sub(r'[\s-]+', '-', value)


def validate_date_range(departure: date, return_date: date) -> None:
    if return_date < departure:
        raise ValueError('return_date must be after departure_date')
