class Maintenance:
    def __init__(self, maintenance_id=0, asset_id=0, maintenance_type="",
                 maintenance_date="", maintenance_cost=0.0, maintenance_status="SCHEDULED"):
        self.maintenance_id = maintenance_id
        self.asset_id = asset_id
        self.maintenance_type = maintenance_type
        self.maintenance_date = maintenance_date
        self.maintenance_cost = maintenance_cost
        self.maintenance_status = maintenance_status

    def __str__(self):
        return (f"Maintenance(ID={self.maintenance_id}, AssetID={self.asset_id}, "
                f"Type={self.maintenance_type}, Date={self.maintenance_date}, "
                f"Cost={self.maintenance_cost}, Status={self.maintenance_status})")
