import csv

roles = {
    "HR Analyst": ["HR Portal", "Employee Records"],
    "Finance Analyst": ["Finance Portal", "Payroll System"],
    "IT Admin": ["HR Portal", "Finance Portal", "Active Directory", "Azure Portal"],
    "Operations Analyst": ["Operations Dashboard"]
}

with open("employees.csv") as f:
    reader = csv.DictReader(f)

    for user in reader:
        fullname = user["firstname"] + " " + user["lastname"]
        role = user["role"]

        print("--------------------------------")
        print(f"USER: {fullname}")
        print(f"ROLE: {role}")
        print("ACCESS:")

        for access in roles[role]:
            print(f"- {access}")

        print()