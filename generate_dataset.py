import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

n_customers = 6000

customer_ids = [f"CUST{str(i).zfill(4)}" for i in range(1, n_customers + 1)]
genders = random.choices(["Male", "Female"], k=n_customers)
senior_citizens = random.choices(["Yes", "No"], weights=[15, 85], k=n_customers)
partners = random.choices(["Yes", "No"], k=n_customers)
dependents = random.choices(["Yes", "No"], weights=[30, 70], k=n_customers)
tenure_months = [random.randint(1, 72) for _ in range(n_customers)]
phone_services = random.choices(["Yes", "No"], weights=[90, 10], k=n_customers)
multiple_lines = random.choices(["Yes", "No", "No phone service"], weights=[40, 45, 15], k=n_customers)
internet_services = random.choices(["DSL", "Fiber optic", "No"], weights=[35, 40, 25], k=n_customers)
online_securities = random.choices(["Yes", "No", "No internet service"], weights=[30, 45, 25], k=n_customers)
online_backups = random.choices(["Yes", "No", "No internet service"], weights=[35, 40, 25], k=n_customers)
device_protections = random.choices(["Yes", "No", "No internet service"], weights=[35, 40, 25], k=n_customers)
tech_supports = random.choices(["Yes", "No", "No internet service"], weights=[30, 45, 25], k=n_customers)
streaming_tvs = random.choices(["Yes", "No", "No internet service"], weights=[35, 40, 25], k=n_customers)
streaming_movies = random.choices(["Yes", "No", "No internet service"], weights=[35, 40, 25], k=n_customers)
contracts = random.choices(["Month-to-month", "One year", "Two year"], weights=[50, 25, 25], k=n_customers)
paperless_billings = random.choices(["Yes", "No"], weights=[60, 40], k=n_customers)
payment_methods = random.choices(
    ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"],
    weights=[35, 20, 25, 20],
    k=n_customers
)

monthly_charges = []
for i in range(n_customers):
    if internet_services[i] == "No":
        monthly_charges.append(round(random.uniform(18, 35), 2))
    elif internet_services[i] == "DSL":
        monthly_charges.append(round(random.uniform(30, 75), 2))
    else:
        monthly_charges.append(round(random.uniform(60, 115), 2))

total_charges = [round(monthly_charges[i] * tenure_months[i] + random.uniform(-50, 50), 2) for i in range(n_customers)]
total_charges = [max(tc, monthly_charges[i]) for i, tc in enumerate(total_charges)]

churn = []
for i in range(n_customers):
    churn_score = 0

    if contracts[i] == "Month-to-month":
        churn_score += 30
    elif contracts[i] == "One year":
        churn_score += 10
    else:
        churn_score += 3

    if tenure_months[i] <= 6:
        churn_score += 25
    elif tenure_months[i] <= 12:
        churn_score += 15
    elif tenure_months[i] <= 24:
        churn_score += 8
    else:
        churn_score += 2

    if monthly_charges[i] > 80:
        churn_score += 15
    elif monthly_charges[i] > 60:
        churn_score += 8

    if tech_supports[i] == "No":
        churn_score += 10

    if online_securities[i] == "No":
        churn_score += 5

    if payment_methods[i] == "Electronic check":
        churn_score += 10

    if internet_services[i] == "Fiber optic":
        churn_score += 8

    if paperless_billings[i] == "Yes":
        churn_score += 3

    if dependents[i] == "No":
        churn_score += 3

    if partners[i] == "No":
        churn_score += 2

    churn_prob = min(churn_score / 100, 0.95)
    churn.append("Yes" if random.random() < churn_prob else "No")

df = pd.DataFrame({
    "Customer_ID": customer_ids,
    "Gender": genders,
    "Senior_Citizen": senior_citizens,
    "Partner": partners,
    "Dependents": dependents,
    "Tenure_Months": tenure_months,
    "Phone_Service": phone_services,
    "Multiple_Lines": multiple_lines,
    "Internet_Service": internet_services,
    "Online_Security": online_securities,
    "Online_Backup": online_backups,
    "Device_Protection": device_protections,
    "Tech_Support": tech_supports,
    "Streaming_TV": streaming_tvs,
    "Streaming_Movies": streaming_movies,
    "Contract": contracts,
    "Paperless_Billing": paperless_billings,
    "Payment_Method": payment_methods,
    "Monthly_Charges": monthly_charges,
    "Total_Charges": total_charges,
    "Churn": churn
})

df.to_csv("data/raw/churn_data.csv", index=False)

churn_count = df["Churn"].value_counts()
churn_percent = df["Churn"].value_counts(normalize=True) * 100

print("Dataset created successfully!")
print(f"Total customers: {len(df)}")
print(f"\nChurn distribution:")
print(f"No:  {churn_count['No']} ({churn_percent['No']:.1f}%)")
print(f"Yes: {churn_count['Yes']} ({churn_percent['Yes']:.1f}%)")
print(f"\nSaved to: data/raw/churn_data.csv")