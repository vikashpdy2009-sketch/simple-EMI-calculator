# Simple EMI Calculator

# Input values
principal = float(input("Enter loan amount: "))
annual_interest_rate = float(input("Enter annual interest rate (%): "))
loan_tenure_years = float(input("Enter loan tenure (years): "))

# Convert annual interest rate to monthly rate
monthly_interest_rate = annual_interest_rate / (12 * 100)

# Convert tenure to months
months = int(loan_tenure_years * 12)

# EMI Formula
emi = (principal * monthly_interest_rate * (1 + monthly_interest_rate) ** months) / \
      ((1 + monthly_interest_rate) ** months - 1)

# Total payment and interest
total_payment = emi * months
total_interest = total_payment - principal

# Output
print(f"\nMonthly EMI: ₹{emi:.2f}")
print(f"Total Payment: ₹{total_payment:.2f}")
print(f"Total Interest: ₹{total_interest:.2f}")