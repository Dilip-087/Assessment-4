class HospitalManagement:
    def calculate_billing(self, patient_type, duration, lab_tests=False, insurance=False):
        fee = 500 if duration <= 15 else 1000
        lab_charges = 1200 if lab_tests else 0

        # Type specific rules
        if patient_type == "Senior Citizen":
            fee *= 0.50 # 50% concession
        elif patient_type == "Follow-up":
            fee = 200

        gross_total = fee + lab_charges
        coverage = gross_total * 0.80 if insurance else 0 # 80% coverage

        return {"payable": gross_total - coverage}
