import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("C:/Users/Nitish/Downloads/customer-churn-analysis/data/telco_customer_churn.csv")

# Basic info
print(df.head())
print(df.info())

# Data cleaning
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df.dropna(inplace=True)

# Churn distribution
churn_counts = df['Churn'].value_counts()
print(churn_counts)

# Churn rate
churn_rate = churn_counts['Yes'] / churn_counts.sum() * 100
print(f"Churn Rate: {churn_rate:.2f}%")

# Churn vs tenure
plt.figure()
df.boxplot(column='tenure', by='Churn')
plt.title("Tenure vs Churn")
plt.suptitle("")
plt.xlabel("Churn")
plt.ylabel("Tenure (Months)")
plt.savefig("C:/Users/Nitish/Downloads/customer-churn-analysis/outputs/tenure_vs_churn.png")
plt.close()

# Churn vs Monthly Charges
plt.figure()
df.boxplot(column='MonthlyCharges', by='Churn')
plt.title("Monthly Charges vs Churn")
plt.suptitle("")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")
plt.savefig("C:/Users/Nitish/Downloads/customer-churn-analysis/outputs/monthly_charges_vs_churn.png")
plt.close()

print("Analysis completed. Plots saved in outputs folder.")