# src/loan_processing.py

class LoanProcessingSystem:
    def calculate_loan(self, customer_id, age, monthly_salary, existing_loan, 
                       credit_score, employment_type, requested_amount, tenure):
        
        # 1. Input & Exception Validation
        if age < 18 or age > 70:
            raise ValueError("Invalid Age")
        if monthly_salary <= 0:
            raise ValueError("Invalid Salary")
            
        # 2. Calculations
        dti_ratio = (existing_loan / monthly_salary) * 100 if monthly_salary > 0 else 100
        
        # Determine baseline eligibility 
        if credit_score >= 750 and dti_ratio < 40:
            eligible_amount = monthly_salary * 10
            interest_rate = 8.5 if employment_type == "Salaried" else 9.5
            status = "Approved"
        elif credit_score >= 650 and dti_ratio < 50:
            eligible_amount = monthly_salary * 5
            interest_rate = 10.5
            status = "Approved"
        else:
            eligible_amount = 0
            interest_rate = 0
            status = "Rejected"
            
        # Quick rough EMI Estimation
        emi = (requested_amount * (1 + (interest_rate/100))) / tenure if status == "Approved" else 0
        
        return {
            "dti_ratio": dti_ratio,
            "eligible_amount": min(eligible_amount, requested_amount),
            "interest_rate": interest_rate,
            "emi": emi,
            "status": status
        }
