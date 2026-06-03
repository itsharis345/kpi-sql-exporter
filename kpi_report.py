import csv
from datetime import datetime

# Simulating a SQL query result for a weekly KPI report
# In a real environment, this would be: cursor.execute("SELECT department, total_sales, active_users FROM weekly_kpis")
simulated_sql_results = [
    {"department": "Sales", "total_revenue": 45000, "active_users": 120},
    {"department": "Support", "total_revenue": 0, "active_users": 340},
    {"department": "Engineering", "total_revenue": 0, "active_users": 85}
]

def generate_kpi_report():
    filename = f"Weekly_KPI_Report_{datetime.now().strftime('%Y%m%d')}.csv"
    print(f"[INFO] Connecting to database and extracting weekly metrics...")
    
    # Exporting the SQL data to a CSV (Excel-compatible) format
    with open(filename, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["department", "total_revenue", "active_users"])
        writer.writeheader()
        for row in simulated_sql_results:
            writer.writerow(row)
            
    print(f"[SUCCESS] KPI Report generated successfully: {filename}")

if __name__ == "__main__":
    generate_kpi_report()