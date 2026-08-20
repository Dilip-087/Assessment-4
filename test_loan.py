# tests/test_loan.py
import pytest
from src.loan_processing import LoanProcessingSystem

def test_loan_processing_qa():
    sys = LoanProcessingSystem()
    
    # QA Test 1: Ideal conditions (Approved)
    res = sys.calculate_loan("C101", 30, 50000, 5000, 800, "Salaried", 100000, 12)
    assert res["status"] == "Approved"
    assert res["dti_ratio"] == 10.0
    
    # QA Test 2: Poor credit score boundary (Rejected)
    res_poor_credit = sys.calculate_loan("C102", 30, 50000, 5000, 500, "Salaried", 100000, 12)
    assert res_poor_credit["status"] == "Rejected"
    
    # QA Test 3: Exception Handling - Invalid Age
    with pytest.raises(ValueError, match="Invalid Age"):
        sys.calculate_loan("C103", 16, 50000, 5000, 750, "Salaried", 100000, 12)

    # QA Test 4: Exception Handling - Invalid Salary
    with pytest.raises(ValueError, match="Invalid Salary"):
        sys.calculate_loan("C104", 25, -100, 5000, 750, "Salaried", 100000, 12)
