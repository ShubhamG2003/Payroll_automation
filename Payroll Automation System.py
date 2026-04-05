import pandas as pd

# -------------------------------
# SAMPLE EMPLOYEE DATA
# -------------------------------
data = {
    "Employee_ID": [101, 102, 103],
    "Name": ["Alice", "Bob", "Charlie"],
    "Basic_Salary": [50000, 60000, 55000],
    "Bonus": [5000, 6000, 4000],
    "Deductions": [2000, 2500, 1500]
}

df = pd.DataFrame(data)

# -------------------------------
# PAYROLL CALCULATION
# -------------------------------
def calculate_salary(df):
    df["Gross_Salary"] = df["Basic_Salary"] + df["Bonus"]
    df["Net_Salary"] = df["Gross_Salary"] - df["Deductions"]
    return df

# -------------------------------
# TAX CALCULATION
# -------------------------------
def apply_tax(df):
    def tax_calc(salary):
        if salary > 60000:
            return salary * 0.20
        elif salary > 50000:
            return salary * 0.10
        else:
            return salary * 0.05

    df["Tax"] = df["Net_Salary"].apply(tax_calc)
    df["Final_Salary"] = df["Net_Salary"] - df["Tax"]
    return df

# -------------------------------
# GENERATE REPORT
# -------------------------------
def generate_report(df):
    print("\n--- Payroll Report ---\n")
    print(df[["Employee_ID", "Name", "Final_Salary"]])

# -------------------------------
# SAVE TO EXCEL
# -------------------------------
def save_to_excel(df):
    df.to_excel("payroll_output.xlsx", index=False)
    print("\nExcel file generated: payroll_output.xlsx")

# -------------------------------
# MAIN FUNCTION
# -------------------------------
def main():
    payroll_df = calculate_salary(df)
    payroll_df = apply_tax(payroll_df)

    generate_report(payroll_df)
    save_to_excel(payroll_df)

# -------------------------------
# RUN SCRIPT
# -------------------------------
if __name__ == "__main__":
    main()