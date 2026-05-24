import sqlite3

# Create in-memory database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Enable foreign keys
cursor.execute("PRAGMA foreign_keys = ON")

# Create departments table
cursor.execute("""
CREATE TABLE departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    location TEXT
)
""")

# Create employees table
cursor.execute("""
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    role TEXT,
    salary REAL,
    department_id INTEGER,
    FOREIGN KEY (department_id) REFERENCES departments(id)
)
""")

# Create projects table
cursor.execute("""
CREATE TABLE projects (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    employee_id INTEGER,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
)
""")

# Insert departments
departments = [
    (1, "Engineering", "New York"),
    (2, "Marketing", "Chicago"),
    (3, "Human Resources", "Boston"),
    (4, "Finance", "Seattle")  # No employees
]

cursor.executemany(
    "INSERT INTO departments VALUES (?, ?, ?)",
    departments
)

# Insert employees (8 total)
employees = [
    (1, "Alice Johnson", "Software Engineer", 95000, 1),
    (2, "Bob Smith", "Senior Developer", 110000, 1),
    (3, "Charlie Brown", "DevOps Engineer", 100000, 1),
    (4, "Diana Prince", "Marketing Manager", 85000, 2),
    (5, "Ethan Hunt", "Marketing Specialist", 70000, 2),
    (6, "Fiona Green", "HR Manager", 80000, 3),
    (7, "George White", "Recruiter", 65000, 3),
    (8, "Hannah Lee", "HR Assistant", 50000, 3)
]

cursor.executemany(
    "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
    employees
)

# Insert projects
projects = [
    (1, "Website Redesign", 1),
    (2, "Cloud Migration", 2),
    (3, "Marketing Campaign", 4),
    (4, "Employee Onboarding Program", 6)
]

cursor.executemany(
    "INSERT INTO projects VALUES (?, ?, ?)",
    projects
)

# -----------------------------
# Query 1
# -----------------------------
print("\nQUERY 1: Employees with Department Names")
print("-" * 50)

cursor.execute("""
SELECT e.name, d.name
FROM employees e
INNER JOIN departments d
ON e.department_id = d.id
""")

for employee, department in cursor.fetchall():
    print(f"{employee} - {department}")

# -----------------------------
# Query 2
# -----------------------------
print("\nQUERY 2: All Departments (Including Empty Ones)")
print("-" * 50)

cursor.execute("""
SELECT d.name, e.name
FROM departments d
LEFT JOIN employees e
ON d.id = e.department_id
ORDER BY d.name
""")

for department, employee in cursor.fetchall():
    print(f"Department: {department}, Employee: {employee}")

# -----------------------------
# Query 3
# -----------------------------
print("\nQUERY 3: Employees and Projects They Lead")
print("-" * 50)

cursor.execute("""
SELECT e.name, p.title
FROM employees e
LEFT JOIN projects p
ON e.id = p.employee_id
ORDER BY e.name
""")

for employee, project in cursor.fetchall():
    print(f"{employee} - {project if project else 'No Project'}")

# -----------------------------
# Query 4
# -----------------------------
print("\nQUERY 4: Employees Who Don't Lead Any Project")
print("-" * 50)

cursor.execute("""
SELECT e.name
FROM employees e
LEFT JOIN projects p
ON e.id = p.employee_id
WHERE p.id IS NULL
""")

for (employee,) in cursor.fetchall():
    print(employee)

# -----------------------------
# Query 5
# -----------------------------
print("\nQUERY 5: Projects with Lead and Department")
print("-" * 50)

cursor.execute("""
SELECT p.title, e.name, d.name
FROM projects p
JOIN employees e
ON p.employee_id = e.id
JOIN departments d
ON e.department_id = d.id
""")

for project, lead, department in cursor.fetchall():
    print(
        f"Project: {project}, "
        f"Lead: {lead}, "
        f"Department: {department}"
    )

# Close connection
conn.close()