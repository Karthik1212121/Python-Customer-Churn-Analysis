import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("01 Data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Display first 5 rows
print(df.head())
# Dataset Information
print("\nDataset Information:")
print(df.info())

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())
# Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())
# Churn Distribution
print("\nChurn Distribution:")
print(df["Churn"].value_counts())
# Churn Distribution Chart
churn = df["Churn"].value_counts()

churn.plot(
    kind="bar",
    figsize=(6,4)
)

plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/churn_distribution.png")

plt.show()
# Gender Distribution
print("\nGender Distribution:")
print(df["gender"].value_counts())

gender = df["gender"].value_counts()

gender.plot(
    kind="bar",
    figsize=(6,4)
)

plt.title("Customer Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/gender_distribution.png")

plt.show()
# Senior Citizen Distribution
print("\nSenior Citizen Distribution:")
print(df["SeniorCitizen"].value_counts())

senior = df["SeniorCitizen"].value_counts()

senior.plot(
    kind="bar",
    figsize=(6,4)
)

plt.title("Senior Citizen Distribution")
plt.xlabel("Senior Citizen")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/senior_citizen_distribution.png")

plt.show()
# Contract Type Distribution
print("\nContract Type Distribution:")
print(df["Contract"].value_counts())

contract = df["Contract"].value_counts()

contract.plot(
    kind="bar",
    figsize=(7,4)
)

plt.title("Contract Type Distribution")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/contract_distribution.png")

plt.show()
# Payment Method Distribution
print("\nPayment Method Distribution:")
print(df["PaymentMethod"].value_counts())

payment = df["PaymentMethod"].value_counts()

payment.plot(
    kind="bar",
    figsize=(10,5)
)

plt.title("Payment Method Distribution")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")

plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig("03 Output/payment_method_distribution.png")

plt.show()
# Internet Service Distribution
print("\nInternet Service Distribution:")
print(df["InternetService"].value_counts())

internet = df["InternetService"].value_counts()

internet.plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Internet Service Distribution")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/internet_service_distribution.png")

plt.show()
# Monthly Charges Histogram

plt.figure(figsize=(8,5))

plt.hist(df["MonthlyCharges"], bins=20)

plt.title("Monthly Charges Distribution")
plt.xlabel("Monthly Charges")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/monthly_charges_distribution.png")

plt.show()
# Churn by Contract Type

contract_churn = pd.crosstab(df["Contract"], df["Churn"])

print("\nChurn by Contract Type:")
print(contract_churn)

contract_churn.plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/churn_by_contract.png")

plt.show()
# Churn by Internet Service

internet_churn = pd.crosstab(df["InternetService"], df["Churn"])

print("\nChurn by Internet Service:")
print(internet_churn)

internet_churn.plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Churn by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/churn_by_internet_service.png")

plt.show()
# Churn by Payment Method

payment_churn = pd.crosstab(df["PaymentMethod"], df["Churn"])

print("\nChurn by Payment Method:")
print(payment_churn)

payment_churn.plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Churn by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/churn_by_payment_method.png")

plt.show()
# Churn by Gender

gender_churn = pd.crosstab(df["gender"], df["Churn"])

print("\nChurn by Gender:")
print(gender_churn)

gender_churn.plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Churn by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/churn_by_gender.png")

plt.show()
# Churn by Senior Citizen

senior_churn = pd.crosstab(df["SeniorCitizen"], df["Churn"])

print("\nChurn by Senior Citizen:")
print(senior_churn)

senior_churn.plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Churn by Senior Citizen")
plt.xlabel("Senior Citizen")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig("03 Output/churn_by_senior_citizen.png")

plt.show()
print("\n========== BUSINESS INSIGHTS ==========")

print("1. Most customers stay with the company (Churn = No).")
print("2. Month-to-month contract customers have the highest churn.")
print("3. Fiber optic customers show higher churn than DSL customers.")
print("4. Electronic check users have relatively higher churn.")
print("5. Senior citizens have a higher churn rate than non-senior customers.")
print("6. Monthly charges are higher for many customers who churn.")
print("7. Long-term contracts (One year and Two year) help reduce churn.")

print("=======================================")
