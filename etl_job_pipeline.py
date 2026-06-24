import pandas as pd
import mysql.connector

print("Job Market Analytics Started")

# Extract
df = pd.read_csv("data/jobs.csv")

print("\nOriginal Data")
print(df)

# Transform
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

print("\nCleaned Data")
print(df)

# Load

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="laksh@24",
    database="job_market"
)

cursor = connection.cursor()

cursor.execute("DELETE FROM jobs")

for index, row in df.iterrows():

    sql = """
    INSERT INTO jobs
    (job_id, role, company, location, salary, skill)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        int(row["JobID"]),
        row["Role"],
        row["Company"],
        row["Location"],
        int(row["Salary"]),
        row["Skill"]
    )

    cursor.execute(sql, values)

connection.commit()

print("\nData Loaded Successfully")

# Analytics Report

salary_report = df.groupby("Role")["Salary"].mean()

print("\nAverage Salary by Role")
print(salary_report)

salary_report.to_csv("reports/salary_report.csv")

print("\nReport Generated Successfully")

cursor.close()
connection.close()

print("\nProject Completed Successfully")