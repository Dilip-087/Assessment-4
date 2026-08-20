from hospital_management import HospitalManagement

def test_hospital_qa():
    hm = HospitalManagement()
    # Test 1: Senior citizen discount rule check
    res = hm.calculate_billing("Senior Citizen", 10, lab_tests=False, insurance=False)
    assert res['payable'] == 250 # 50% of 500
