from src import import_data
import pandas as pd


# Run import
import_data.run_import()

# Load processed file
file_path = 'data/processed/patients_encrypted.csv'
df = pd.read_csv(file_path)
print(f"Loaded {file_path} with {len(df)} rows.")

# Data Quality Checks
# Missing values
missing_values = df.isnull().sum()
print("Missing values per column:")
print(missing_values)

# Duplicates
duplicates = df.duplicated().sum()
print(f"Number of duplicate rows: {duplicates}")

# Invalid ages
invalid_ages = df[df['Age'] <= 0]
print(f"Rows with invalid ages:\n{invalid_ages}")

# Invalid emails
invalid_emails = df[~df['Email'].str.contains('@', na=False)]
print(f"Rows with invalid emails:\n{invalid_emails}")

# Validation report dictionary
validation_report = {
    'total_records': len(df),
    'missing_values': missing_values.to_dict(),
    'duplicates': duplicates,
    'invalid_ages': len(invalid_ages),
    'invalid_emails': len(invalid_emails)
}

print("Validation report dictionary:")
print(validation_report)

import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Step 3: Generate Reports
# -----------------------------

# Convert validation dictionary to DataFrame
report_df = pd.DataFrame([
    {'Metric': 'Total Records', 'Value': validation_report['total_records']},
    {'Metric': 'Duplicate Rows', 'Value': validation_report['duplicates']},
    {'Metric': 'Invalid Ages', 'Value': validation_report['invalid_ages']},
    {'Metric': 'Invalid Emails', 'Value': validation_report['invalid_emails']}
])

# Add missing values per column
for col, count in validation_report['missing_values'].items():
    report_df = pd.concat([report_df, pd.DataFrame([{'Metric': f'Missing {col}', 'Value': count}])], ignore_index=True)

# Save reports
csv_path = 'reports/data_quality_report.csv'
excel_path = 'reports/data_quality_report.xlsx'
report_df.to_csv(csv_path, index=False)
report_df.to_excel(excel_path, index=False)

print(f"Reports saved at {csv_path} and {excel_path}")

# Optional: Plot missing values
missing_counts = validation_report['missing_values']
plt.bar(missing_counts.keys(), missing_counts.values())
plt.title('Missing Values per Column')
plt.ylabel('Count')
plt.savefig('reports/missing_values_chart.png')
plt.show()
