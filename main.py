from dao.asset_repository_impl import AssetRepositoryImpl
from model.employee import Employee
from model.vendor import Vendor
from model.asset import Asset
from model.maintenance import Maintenance
from model.allocation import Allocation
from exception.employee_not_found_exception import EmployeeNotFoundException
from exception.vendor_not_found_exception import VendorNotFoundException
from exception.invalid_cost_exception import InvalidCostException
from exception.asset_closure_exception import AssetClosureException


class ITAssetApp:

    def __init__(self):
        self.repo = AssetRepositoryImpl()

    def display_menu(self):
        print("\n====================================================")
        print("        IT ASSET AND HARDWARE INVENTORY MANAGEMENT")
        print("====================================================")
        print()
        print("--- Employee Management ---")
        print("1. Add Employee")
        print("2. Update Employee")
        print("3. Delete Employee")
        print("4. View Employee by ID")
        print()
        print("--- Vendor Management ---")
        print("5. Add Vendor")
        print("6. Update Vendor")
        print("7. Delete Vendor")
        print()
        print("--- Asset Management ---")
        print("8. Add Asset")
        print("9. Update Asset Status")
        print("10. View Assets by Vendor")
        print()
        print("--- Maintenance Management ---")
        print("11. Schedule Maintenance")
        print("12. Update Maintenance Status")
        print("13. View Maintenances by Asset")
        print()
        print("--- Allocation Management ---")
        print("14. Allocate Asset")
        print("15. Update Allocation Status")
        print("16. View Allocations by Employee")
        print()
        print("--- System ---")
        print("17. View All Allocations")
        print("18. Exit")
        print("====================================================")

    # -------------------- EMPLOYEE MANAGEMENT --------------------

    def add_employee(self):
        print("\n--- Add Employee ---")
        try:
            name = input("Enter Name: ")
            email = input("Enter Email: ")
            phone = input("Enter Phone: ")
            department = input("Enter Department: ")
            designation = input("Enter Designation: ")
            employee = Employee(name=name, email=email, phone=phone,
                                department=department, designation=designation)
            result = self.repo.add_employee(employee)
            if result:
                print("\nEmployee added successfully!")
            else:
                print("\nFailed to add employee.")
        except Exception as e:
            print(f"Error: {e}")

    def update_employee(self):
        print("\n--- Update Employee ---")
        try:
            employee_id = int(input("Enter Employee ID to update: "))
            employee = self.repo.get_employee_by_id(employee_id)
            employee.name = input("Enter new Name: ")
            employee.email = input("Enter new Email: ")
            employee.phone = input("Enter new Phone: ")
            employee.department = input("Enter new Department: ")
            employee.designation = input("Enter new Designation: ")
            result = self.repo.update_employee(employee)
            if result:
                print("\nEmployee updated successfully!")
            else:
                print("\nFailed to update employee.")
        except EmployeeNotFoundException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    def delete_employee(self):
        print("\n--- Delete Employee ---")
        try:
            employee_id = int(input("Enter Employee ID to delete: "))
            result = self.repo.delete_employee(employee_id)
            if result:
                print("\nEmployee deleted successfully!")
            else:
                print("\nFailed to delete employee.")
        except EmployeeNotFoundException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    def view_employee_by_id(self):
        print("\n--- View Employee by ID ---")
        try:
            employee_id = int(input("Enter Employee ID: "))
            employee = self.repo.get_employee_by_id(employee_id)
            print(f"\nID           : {employee.employee_id}")
            print(f"Name         : {employee.name}")
            print(f"Email        : {employee.email}")
            print(f"Phone        : {employee.phone}")
            print(f"Department   : {employee.department}")
            print(f"Designation  : {employee.designation}")
        except EmployeeNotFoundException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    # -------------------- VENDOR MANAGEMENT --------------------

    def add_vendor(self):
        print("\n--- Add Vendor ---")
        try:
            name = input("Enter Name: ")
            email = input("Enter Email: ")
            phone = input("Enter Phone: ")
            company = input("Enter Company: ")
            address = input("Enter Address: ")
            vendor = Vendor(name=name, email=email, phone=phone,
                            company=company, address=address)
            result = self.repo.add_vendor(vendor)
            if result:
                print("\nVendor added successfully!")
            else:
                print("\nFailed to add vendor.")
        except Exception as e:
            print(f"Error: {e}")

    def update_vendor(self):
        print("\n--- Update Vendor ---")
        try:
            vendor_id = int(input("Enter Vendor ID to update: "))
            vendor = self.repo.get_vendor_by_id(vendor_id)
            vendor.name = input("Enter new Name: ")
            vendor.email = input("Enter new Email: ")
            vendor.phone = input("Enter new Phone: ")
            vendor.company = input("Enter new Company: ")
            vendor.address = input("Enter new Address: ")
            result = self.repo.update_vendor(vendor)
            if result:
                print("\nVendor updated successfully!")
            else:
                print("\nFailed to update vendor.")
        except VendorNotFoundException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    def delete_vendor(self):
        print("\n--- Delete Vendor ---")
        try:
            vendor_id = int(input("Enter Vendor ID to delete: "))
            result = self.repo.delete_vendor(vendor_id)
            if result:
                print("\nVendor deleted successfully!")
            else:
                print("\nFailed to delete vendor.")
        except VendorNotFoundException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    # -------------------- ASSET MANAGEMENT --------------------

    def add_asset(self):
        print("\n--- Add Asset ---")
        try:
            vendor_id = int(input("Enter Vendor ID: "))
            asset_name = input("Enter Asset Name: ")
            asset_type = input("Enter Asset Type: ")
            purchase_date = input("Enter Purchase Date (YYYY-MM-DD): ")
            purchase_cost = float(input("Enter Purchase Cost: "))
            if purchase_cost <= 0:
                raise InvalidCostException("Purchase cost must be greater than 0")
            asset = Asset(vendor_id=vendor_id, asset_name=asset_name, asset_type=asset_type,
                          purchase_date=purchase_date, purchase_cost=purchase_cost)
            result = self.repo.add_asset(asset)
            if result:
                print("\nAsset added successfully with AVAILABLE status!")
            else:
                print("\nFailed to add asset.")
        except InvalidCostException as e:
            print(f"\n{e}")
        except VendorNotFoundException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    def update_asset_status(self):
        print("\n--- Update Asset Status ---")
        try:
            asset_id = int(input("Enter Asset ID: "))
            print("\n1. AVAILABLE")
            print("2. ALLOCATED")
            print("3. UNDER MAINTENANCE")
            print("4. DECOMMISSIONED")
            choice = int(input("\nEnter choice: "))
            status_map = {
                1: "AVAILABLE",
                2: "ALLOCATED",
                3: "UNDER MAINTENANCE",
                4: "DECOMMISSIONED"
            }
            if choice not in status_map:
                print("Invalid choice!")
                return
            asset_status = status_map[choice]
            result = self.repo.update_asset_status(asset_id, asset_status)
            if result:
                print(f"\nAsset status updated to {asset_status} successfully!")
        except AssetClosureException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    def view_assets_by_vendor(self):
        print("\n--- View Assets by Vendor ---")
        try:
            vendor_id = int(input("Enter Vendor ID: "))
            self.repo.get_vendor_by_id(vendor_id)
            assets = self.repo.get_assets_by_vendor(vendor_id)
            if assets:
                print(f"\nASSETS FOR VENDOR ID {vendor_id}\n")
                print("-" * 65)
                for a in assets:
                    print(f"ID={a.asset_id}  Name={a.asset_name}  Type={a.asset_type}  "
                          f"Date={a.purchase_date}  Cost={a.purchase_cost:.2f}  Status={a.asset_status}")
                print("-" * 65)
            else:
                print("\nNo assets found for this vendor.")
        except VendorNotFoundException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    # -------------------- MAINTENANCE MANAGEMENT --------------------

    def schedule_maintenance(self):
        print("\n--- Schedule Maintenance ---")
        try:
            asset_id = int(input("Enter Asset ID: "))
            maintenance_type = input("Enter Maintenance Type: ")
            maintenance_date = input("Enter Maintenance Date (YYYY-MM-DD): ")
            maintenance_cost = float(input("Enter Maintenance Cost: "))
            print("\n1. SCHEDULED")
            print("2. IN PROGRESS")
            print("3. COMPLETED")
            print("4. CANCELLED")
            choice = int(input("\nEnter Maintenance Status choice: "))
            status_map = {1: "SCHEDULED", 2: "IN PROGRESS", 3: "COMPLETED", 4: "CANCELLED"}
            if choice not in status_map:
                print("Invalid choice!")
                return
            maintenance_status = status_map[choice]
            maintenance = Maintenance(asset_id=asset_id, maintenance_type=maintenance_type,
                                      maintenance_date=maintenance_date,
                                      maintenance_cost=maintenance_cost,
                                      maintenance_status=maintenance_status)
            result = self.repo.schedule_maintenance(maintenance)
            if result:
                print("\nMaintenance scheduled successfully!")
            else:
                print("\nFailed to schedule maintenance.")
        except InvalidCostException as e:
            print(f"\n{e}")
        except AssetClosureException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    def update_maintenance_status(self):
        print("\n--- Update Maintenance Status ---")
        try:
            maintenance_id = int(input("Enter Maintenance ID: "))
            print("\n1. SCHEDULED")
            print("2. IN PROGRESS")
            print("3. COMPLETED")
            print("4. CANCELLED")
            choice = int(input("\nEnter choice: "))
            status_map = {1: "SCHEDULED", 2: "IN PROGRESS", 3: "COMPLETED", 4: "CANCELLED"}
            if choice not in status_map:
                print("Invalid choice!")
                return
            maintenance_status = status_map[choice]
            result = self.repo.update_maintenance_status(maintenance_id, maintenance_status)
            if result:
                print(f"\nMaintenance status updated to {maintenance_status} successfully!")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    def view_maintenances_by_asset(self):
        print("\n--- View Maintenances by Asset ---")
        try:
            asset_id = int(input("Enter Asset ID: "))
            self.repo.get_asset_by_id(asset_id)
            maintenances = self.repo.get_maintenances_by_asset(asset_id)
            if maintenances:
                print(f"\n{'Maint ID':<12}{'Type':<20}{'Date':<15}{'Cost':<12}{'Status'}")
                print("-" * 65)
                for m in maintenances:
                    print(f"{m.maintenance_id:<12}{m.maintenance_type:<20}"
                          f"{m.maintenance_date:<15}{m.maintenance_cost:<12.2f}{m.maintenance_status}")
            else:
                print("\nNo maintenance records found for this asset.")
        except AssetClosureException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    # -------------------- ALLOCATION MANAGEMENT --------------------

    def allocate_asset(self):
        print("\n--- Allocate Asset ---")
        try:
            asset_id = int(input("Enter Asset ID: "))
            employee_id = int(input("Enter Employee ID: "))
            allocation_date = input("Enter Allocation Date (YYYY-MM-DD): ")
            return_date = input("Enter Return Date (YYYY-MM-DD or leave blank): ")
            print("\n1. ALLOCATED")
            print("2. RETURNED")
            print("3. LOST")
            print("4. DAMAGED")
            choice = int(input("\nEnter Allocation Status choice: "))
            status_map = {1: "ALLOCATED", 2: "RETURNED", 3: "LOST", 4: "DAMAGED"}
            if choice not in status_map:
                print("Invalid choice!")
                return
            allocation_status = status_map[choice]
            allocation = Allocation(asset_id=asset_id, employee_id=employee_id,
                                    allocation_date=allocation_date,
                                    return_date=return_date,
                                    allocation_status=allocation_status)
            result = self.repo.allocate_asset(allocation)
            if result:
                print("\nAsset allocated successfully!")
            else:
                print("\nFailed to allocate asset.")
        except AssetClosureException as e:
            print(f"\n{e}")
        except EmployeeNotFoundException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    def update_allocation_status(self):
        print("\n--- Update Allocation Status ---")
        try:
            allocation_id = int(input("Enter Allocation ID: "))
            print("\n1. ALLOCATED")
            print("2. RETURNED")
            print("3. LOST")
            print("4. DAMAGED")
            choice = int(input("\nEnter choice: "))
            status_map = {1: "ALLOCATED", 2: "RETURNED", 3: "LOST", 4: "DAMAGED"}
            if choice not in status_map:
                print("Invalid choice!")
                return
            allocation_status = status_map[choice]
            result = self.repo.update_allocation_status(allocation_id, allocation_status)
            if result:
                print(f"\nAllocation status updated to {allocation_status} successfully!")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    def view_allocations_by_employee(self):
        print("\n--- View Allocations by Employee ---")
        try:
            employee_id = int(input("Enter Employee ID: "))
            self.repo.get_employee_by_id(employee_id)
            allocations = self.repo.get_allocations_by_employee(employee_id)
            if allocations:
                print(f"\nALLOCATIONS FOR EMPLOYEE ID {employee_id}\n")
                print("-" * 65)
                for a in allocations:
                    print(f"ID={a.allocation_id}  AssetID={a.asset_id}  "
                          f"AllocDate={a.allocation_date}  "
                          f"ReturnDate={a.return_date}  Status={a.allocation_status}")
                print("-" * 65)
            else:
                print("\nNo allocations found for this employee.")
        except EmployeeNotFoundException as e:
            print(f"\n{e}")
        except ValueError:
            print("Invalid input format!")
        except Exception as e:
            print(f"Error: {e}")

    # -------------------- SYSTEM METHODS --------------------

    def view_all_allocations(self):
        print("\n--- All Allocations ---")
        try:
            allocations = self.repo.get_all_allocations()
            if allocations:
                print(f"\n{'Alloc ID':<11}{'Asset ID':<11}{'Emp ID':<9}"
                      f"{'Alloc Date':<13}{'Return Date':<14}{'Status'}")
                print("-" * 65)
                for a in allocations:
                    print(f"{a.allocation_id:<11}{a.asset_id:<11}{a.employee_id:<9}"
                          f"{a.allocation_date:<13}{a.return_date:<14}{a.allocation_status}")
            else:
                print("\nNo allocations found.")
        except Exception as e:
            print(f"Error: {e}")

    def run(self):
        try:
            while True:
                self.display_menu()
                try:
                    choice = int(input("Enter your choice (1-18): "))
                except ValueError:
                    print("Error: Please enter a valid number!")
                    continue

                if choice == 1:
                    self.add_employee()
                elif choice == 2:
                    self.update_employee()
                elif choice == 3:
                    self.delete_employee()
                elif choice == 4:
                    self.view_employee_by_id()
                elif choice == 5:
                    self.add_vendor()
                elif choice == 6:
                    self.update_vendor()
                elif choice == 7:
                    self.delete_vendor()
                elif choice == 8:
                    self.add_asset()
                elif choice == 9:
                    self.update_asset_status()
                elif choice == 10:
                    self.view_assets_by_vendor()
                elif choice == 11:
                    self.schedule_maintenance()
                elif choice == 12:
                    self.update_maintenance_status()
                elif choice == 13:
                    self.view_maintenances_by_asset()
                elif choice == 14:
                    self.allocate_asset()
                elif choice == 15:
                    self.update_allocation_status()
                elif choice == 16:
                    self.view_allocations_by_employee()
                elif choice == 17:
                    self.view_all_allocations()
                elif choice == 18:
                    print("\nThank you for using IT Asset and Hardware Inventory Management System. Goodbye!")
                    self.repo.close()
                    break
                else:
                    print("\nInvalid choice! Please enter 1-18.")
        except KeyboardInterrupt:
            print("\nProgram terminated.")
            self.repo.close()
        except Exception as e:
            print(f"Unexpected error: {e}")
            self.repo.close()


if __name__ == "__main__":
    app = ITAssetApp()
    app.run()
