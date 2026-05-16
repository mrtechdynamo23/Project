class Vendor:
    def __init__(self, vendor_id=0, name="", email="", phone="", company="", address=""):
        self.vendor_id = vendor_id
        self.name = name
        self.email = email
        self.phone = phone
        self.company = company
        self.address = address

    def __str__(self):
        return (f"Vendor(ID={self.vendor_id}, Name={self.name}, Email={self.email}, "
                f"Phone={self.phone}, Company={self.company}, Address={self.address})")
