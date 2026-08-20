class AirlineReservation:
    def __init__(self):
        self.booked_seats = set()

    def book_flight(self, passenger_id, seat_no, travel_class, available_seats):
        if seat_no in self.booked_seats:
            raise ValueError("Double booking")

        base_fare = 3000 if travel_class == "Economy" else 8000
        # Dynamic pricing: higher fare if seats are running out (< 5 remaining)
        if available_seats < 5:
            base_fare *= 1.5

        self.booked_seats.add(seat_no)
        return {"fare": base_fare, "status": "Confirmed"}
