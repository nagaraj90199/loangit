name = "Nagaraj"
age = 25
income = 30000
credit_score = 720

if age < 21 or income < 15000:
    status = "Rejected (Age or Income criteria not met)"
else:
    if credit_score >= 750:
        status = "Loan Approved"
    else:
        status = "Rejected (Low credit score)"

print("Applicant Name:", name)
print("Age:", age)
print("Income:", income)
print("Credit Score:", credit_score)
print("Loan Status:", status)
