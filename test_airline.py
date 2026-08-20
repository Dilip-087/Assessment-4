import pytest
from airline_reservation import AirlineReservation

def test_airline_qa():
    ar = AirlineReservation()
    ar.book_flight("P101", "12A", "Economy", 10)

    # Test: Double booking exception verification
    with pytest.raises(ValueError, match="Double booking"):
        ar.book_flight("P102", "12A", "Economy", 9)
