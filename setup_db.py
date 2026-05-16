import pyodbc

conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=localhost,1433;'
    'DATABASE=appdb1;'
    'UID=sa;'
    'PWD=examlyMssql@123'
)
conn.autocommit = True
cursor = conn.cursor()

tables = [
    (
        "Employees",
        '''CREATE TABLE Employees (
            employee_id INT PRIMARY KEY IDENTITY(1,1),
            name VARCHAR(100),
            email VARCHAR(100),
            phone VARCHAR(20),
            department VARCHAR(100),
            designation VARCHAR(100)
        )'''
    ),
    (
        "Vendors",
        '''CREATE TABLE Vendors (
            vendor_id INT PRIMARY KEY IDENTITY(1,1),
            name VARCHAR(100),
            email VARCHAR(100),
            phone VARCHAR(20),
            company VARCHAR(100),
            address VARCHAR(200)
        )'''
    ),
    (
        "Assets",
        '''CREATE TABLE Assets (
            asset_id INT PRIMARY KEY IDENTITY(1,1),
            vendor_id INT FOREIGN KEY REFERENCES Vendors(vendor_id),
            asset_name VARCHAR(100),
            asset_type VARCHAR(100),
            purchase_date VARCHAR(50),
            purchase_cost DECIMAL(10,2),
            asset_status VARCHAR(20) DEFAULT 'AVAILABLE'
        )'''
    ),
    (
        "Maintenances",
        '''CREATE TABLE Maintenances (
            maintenance_id INT PRIMARY KEY IDENTITY(1,1),
            asset_id INT FOREIGN KEY REFERENCES Assets(asset_id),
            maintenance_type VARCHAR(100),
            maintenance_date VARCHAR(50),
            maintenance_cost DECIMAL(10,2),
            maintenance_status VARCHAR(20) DEFAULT 'SCHEDULED'
        )'''
    ),
    (
        "Allocations",
        '''CREATE TABLE Allocations (
            allocation_id INT PRIMARY KEY IDENTITY(1,1),
            asset_id INT FOREIGN KEY REFERENCES Assets(asset_id),
            employee_id INT FOREIGN KEY REFERENCES Employees(employee_id),
            allocation_date VARCHAR(50),
            return_date VARCHAR(50),
            allocation_status VARCHAR(20) DEFAULT 'ALLOCATED'
        )'''
    ),
]

for table_name, sql in tables:
    try:
        cursor.execute(sql)
        print(f"[OK] {table_name} created successfully")
    except Exception as e:
        print(f"[SKIP] {table_name}: {e}")

print("\nDatabase setup complete!")
conn.close()
