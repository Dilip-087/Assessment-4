class ParkingManagement:
    def allocate_slot(self, vehicle_type, hours, peak_hour=False):
        rates = {"Bike": 20, "Car": 50, "SUV": 80}
        if vehicle_type not in rates:
            raise ValueError("Wrong vehicle-slot combination")

        base_rate = rates[vehicle_type] * hours
        if peak_hour:
            base_rate *= 1.3 # 30% surge fee

        return {"fee": base_rate}
