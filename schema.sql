-- IT Asset and Hardware Inventory Management System
-- Run against appdb1
-- sqlcmd -S localhost,1433 -U sa -P examlyMssql@123 -d appdb1 -i schema.sql

CREATE TABLE Employees (
    employee_id INT PRIMARY KEY IDENTITY(1,1),
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    department VARCHAR(100),
    designation VARCHAR(100)
);

CREATE TABLE Vendors (
    vendor_id INT PRIMARY KEY IDENTITY(1,1),
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    company VARCHAR(100),
    address VARCHAR(200)
);

CREATE TABLE Assets (
    asset_id INT PRIMARY KEY IDENTITY(1,1),
    vendor_id INT FOREIGN KEY REFERENCES Vendors(vendor_id),
    asset_name VARCHAR(100),
    asset_type VARCHAR(100),
    purchase_date VARCHAR(50),
    purchase_cost DECIMAL(10,2),
    asset_status VARCHAR(20) DEFAULT 'AVAILABLE'
);

CREATE TABLE Maintenances (
    maintenance_id INT PRIMARY KEY IDENTITY(1,1),
    asset_id INT FOREIGN KEY REFERENCES Assets(asset_id),
    maintenance_type VARCHAR(100),
    maintenance_date VARCHAR(50),
    maintenance_cost DECIMAL(10,2),
    maintenance_status VARCHAR(20) DEFAULT 'SCHEDULED'
);

CREATE TABLE Allocations (
    allocation_id INT PRIMARY KEY IDENTITY(1,1),
    asset_id INT FOREIGN KEY REFERENCES Assets(asset_id),
    employee_id INT FOREIGN KEY REFERENCES Employees(employee_id),
    allocation_date VARCHAR(50),
    return_date VARCHAR(50),
    allocation_status VARCHAR(20) DEFAULT 'ALLOCATED'
);
