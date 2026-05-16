from typing import List
from dao.asset_repository import AssetRepository
from model.employee import Employee
from model.vendor import Vendor
from model.asset import Asset
from model.maintenance import Maintenance
from model.allocation import Allocation
from exception.employee_not_found_exception import EmployeeNotFoundException
from exception.vendor_not_found_exception import VendorNotFoundException
from exception.invalid_cost_exception import InvalidCostException
from exception.asset_closure_exception import AssetClosureException
from util.db_connection import DBConnection


class AssetRepositoryImpl(AssetRepository):

    def __init__(self):
        self.conn = DBConnection.get_connection()
        self.cursor = self.conn.cursor()

    # -------------------- EMPLOYEE METHODS --------------------

    def add_employee(self, employee: Employee) -> bool:
        try:
            self.cursor.execute(
                "INSERT INTO Employees (name, email, phone, department, designation) "
                "VALUES (?, ?, ?, ?, ?)",
                (employee.name, employee.email, employee.phone,
                 employee.department, employee.designation)
            )
            self.conn.commit()
            return True
        except Exception:
            return False

    def update_employee(self, employee: Employee) -> bool:
        self.get_employee_by_id(employee.employee_id)
        self.cursor.execute(
            "UPDATE Employees SET name=?, email=?, phone=?, department=?, designation=? "
            "WHERE employee_id=?",
            (employee.name, employee.email, employee.phone,
             employee.department, employee.designation, employee.employee_id)
        )
        self.conn.commit()
        return True

    def delete_employee(self, employee_id: int) -> bool:
        self.get_employee_by_id(employee_id)
        self.cursor.execute(
            "DELETE FROM Employees WHERE employee_id=?", (employee_id,)
        )
        self.conn.commit()
        return True

    def get_employee_by_id(self, employee_id: int) -> Employee:
        self.cursor.execute(
            "SELECT * FROM Employees WHERE employee_id=?", (employee_id,)
        )
        row = self.cursor.fetchone()
        if row is None:
            raise EmployeeNotFoundException(f"Employee with ID {employee_id} not found")
        return Employee(row[0], row[1], row[2], row[3], row[4], row[5])

    # -------------------- VENDOR METHODS --------------------

    def add_vendor(self, vendor: Vendor) -> bool:
        try:
            self.cursor.execute(
                "INSERT INTO Vendors (name, email, phone, company, address) "
                "VALUES (?, ?, ?, ?, ?)",
                (vendor.name, vendor.email, vendor.phone, vendor.company, vendor.address)
            )
            self.conn.commit()
            return True
        except Exception:
            return False

    def update_vendor(self, vendor: Vendor) -> bool:
        self.get_vendor_by_id(vendor.vendor_id)
        self.cursor.execute(
            "UPDATE Vendors SET name=?, email=?, phone=?, company=?, address=? "
            "WHERE vendor_id=?",
            (vendor.name, vendor.email, vendor.phone,
             vendor.company, vendor.address, vendor.vendor_id)
        )
        self.conn.commit()
        return True

    def delete_vendor(self, vendor_id: int) -> bool:
        self.get_vendor_by_id(vendor_id)
        self.cursor.execute(
            "DELETE FROM Vendors WHERE vendor_id=?", (vendor_id,)
        )
        self.conn.commit()
        return True

    def get_vendor_by_id(self, vendor_id: int) -> Vendor:
        self.cursor.execute(
            "SELECT * FROM Vendors WHERE vendor_id=?", (vendor_id,)
        )
        row = self.cursor.fetchone()
        if row is None:
            raise VendorNotFoundException(f"Vendor with ID {vendor_id} not found")
        return Vendor(row[0], row[1], row[2], row[3], row[4], row[5])

    # -------------------- ASSET METHODS --------------------

    def add_asset(self, asset: Asset) -> bool:
        if asset.purchase_cost <= 0:
            raise InvalidCostException("Purchase cost must be greater than 0")
        self.get_vendor_by_id(asset.vendor_id)
        self.cursor.execute(
            "INSERT INTO Assets (vendor_id, asset_name, asset_type, purchase_date, "
            "purchase_cost, asset_status) VALUES (?, ?, ?, ?, ?, ?)",
            (asset.vendor_id, asset.asset_name, asset.asset_type,
             asset.purchase_date, asset.purchase_cost, asset.asset_status)
        )
        self.conn.commit()
        return True

    def update_asset_status(self, asset_id: int, asset_status: str) -> bool:
        valid_statuses = ["AVAILABLE", "ALLOCATED", "UNDER MAINTENANCE", "DECOMMISSIONED"]
        if asset_status not in valid_statuses:
            raise AssetClosureException(f"Invalid asset status: {asset_status}")
        self.get_asset_by_id(asset_id)
        self.cursor.execute(
            "UPDATE Assets SET asset_status=? WHERE asset_id=?",
            (asset_status, asset_id)
        )
        self.conn.commit()
        return True

    def get_assets_by_vendor(self, vendor_id: int) -> List[Asset]:
        self.get_vendor_by_id(vendor_id)
        self.cursor.execute(
            "SELECT * FROM Assets WHERE vendor_id=?", (vendor_id,)
        )
        rows = self.cursor.fetchall()
        return [Asset(r[0], r[1], r[2], r[3], r[4], float(r[5]), r[6]) for r in rows]

    def get_asset_by_id(self, asset_id: int) -> Asset:
        self.cursor.execute(
            "SELECT * FROM Assets WHERE asset_id=?", (asset_id,)
        )
        row = self.cursor.fetchone()
        if row is None:
            raise AssetClosureException(f"Asset with ID {asset_id} not found")
        return Asset(row[0], row[1], row[2], row[3], row[4], float(row[5]), row[6])

    # -------------------- MAINTENANCE METHODS --------------------

    def schedule_maintenance(self, maintenance: Maintenance) -> bool:
        if maintenance.maintenance_cost < 0:
            raise InvalidCostException("Maintenance cost must be >= 0")
        if not maintenance.maintenance_date or maintenance.maintenance_date.strip() == "":
            raise AssetClosureException("Maintenance date must not be empty")
        self.get_asset_by_id(maintenance.asset_id)
        self.cursor.execute(
            "INSERT INTO Maintenances (asset_id, maintenance_type, maintenance_date, "
            "maintenance_cost, maintenance_status) VALUES (?, ?, ?, ?, ?)",
            (maintenance.asset_id, maintenance.maintenance_type, maintenance.maintenance_date,
             maintenance.maintenance_cost, maintenance.maintenance_status)
        )
        self.conn.commit()
        return True

    def update_maintenance_status(self, maintenance_id: int, maintenance_status: str) -> bool:
        valid_statuses = ["SCHEDULED", "IN PROGRESS", "COMPLETED", "CANCELLED"]
        if maintenance_status not in valid_statuses:
            raise ValueError(f"Invalid maintenance status: {maintenance_status}")
        self.cursor.execute(
            "UPDATE Maintenances SET maintenance_status=? WHERE maintenance_id=?",
            (maintenance_status, maintenance_id)
        )
        self.conn.commit()
        return True

    def get_maintenances_by_asset(self, asset_id: int) -> List[Maintenance]:
        self.get_asset_by_id(asset_id)
        self.cursor.execute(
            "SELECT * FROM Maintenances WHERE asset_id=?", (asset_id,)
        )
        rows = self.cursor.fetchall()
        return [Maintenance(r[0], r[1], r[2], r[3], float(r[4]), r[5]) for r in rows]

    # -------------------- ALLOCATION METHODS --------------------

    def allocate_asset(self, allocation: Allocation) -> bool:
        if not allocation.allocation_date or allocation.allocation_date.strip() == "":
            raise AssetClosureException("Allocation date must not be empty")
        self.get_asset_by_id(allocation.asset_id)
        self.get_employee_by_id(allocation.employee_id)
        self.cursor.execute(
            "INSERT INTO Allocations (asset_id, employee_id, allocation_date, "
            "return_date, allocation_status) VALUES (?, ?, ?, ?, ?)",
            (allocation.asset_id, allocation.employee_id, allocation.allocation_date,
             allocation.return_date, allocation.allocation_status)
        )
        self.conn.commit()
        return True

    def update_allocation_status(self, allocation_id: int, allocation_status: str) -> bool:
        valid_statuses = ["ALLOCATED", "RETURNED", "LOST", "DAMAGED"]
        if allocation_status not in valid_statuses:
            raise ValueError(f"Invalid allocation status: {allocation_status}")
        self.cursor.execute(
            "UPDATE Allocations SET allocation_status=? WHERE allocation_id=?",
            (allocation_status, allocation_id)
        )
        self.conn.commit()
        return True

    def get_allocations_by_employee(self, employee_id: int) -> List[Allocation]:
        self.get_employee_by_id(employee_id)
        self.cursor.execute(
            "SELECT * FROM Allocations WHERE employee_id=?", (employee_id,)
        )
        rows = self.cursor.fetchall()
        return [Allocation(r[0], r[1], r[2], r[3], r[4], r[5]) for r in rows]

    def get_all_allocations(self) -> List[Allocation]:
        self.cursor.execute("SELECT * FROM Allocations")
        rows = self.cursor.fetchall()
        return [Allocation(r[0], r[1], r[2], r[3], r[4], r[5]) for r in rows]

    def close(self):
        self.cursor.close()
        DBConnection.close_connection()
