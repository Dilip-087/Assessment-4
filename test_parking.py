import pytest
from parking_management import ParkingManagement

def test_parking_qa():
    pm = ParkingManagement()
    # Test 1: Peak hour rate pricing check
    res = pm.allocate_slot("Car", 2, peak_hour=True)
    assert res['fee'] == 130 # (50 * 2) * 1.3

    # Test 2: Invalid vehicle exception validation
    with pytest.raises(ValueError, match="Wrong vehicle-slot combination"):
        pm.allocate_slot("Truck", 2)
