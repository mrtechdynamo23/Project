class Asset:
    def __init__(self, asset_id=0, vendor_id=0, asset_name="", asset_type="",
                 purchase_date="", purchase_cost=0.0, asset_status="AVAILABLE"):
        self.asset_id = asset_id
        self.vendor_id = vendor_id
        self.asset_name = asset_name
        self.asset_type = asset_type
        self.purchase_date = purchase_date
        self.purchase_cost = purchase_cost
        self.asset_status = asset_status

    def __str__(self):
        return (f"Asset(ID={self.asset_id}, VendorID={self.vendor_id}, Name={self.asset_name}, "
                f"Type={self.asset_type}, Date={self.purchase_date}, "
                f"Cost={self.purchase_cost}, Status={self.asset_status})")
