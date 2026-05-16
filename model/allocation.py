class Allocation:
    def __init__(self, allocation_id=0, asset_id=0, employee_id=0,
                 allocation_date="", return_date="", allocation_status="ALLOCATED"):
        self.allocation_id = allocation_id
        self.asset_id = asset_id
        self.employee_id = employee_id
        self.allocation_date = allocation_date
        self.return_date = return_date
        self.allocation_status = allocation_status

    def __str__(self):
        return (f"Allocation(ID={self.allocation_id}, AssetID={self.asset_id}, "
                f"EmployeeID={self.employee_id}, AllocDate={self.allocation_date}, "
                f"ReturnDate={self.return_date}, Status={self.allocation_status})")
