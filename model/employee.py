class Employee:
    def __init__(self, employee_id=0, name="", email="", phone="", department="", designation=""):
        self.employee_id = employee_id
        self.name = name
        self.email = email
        self.phone = phone
        self.department = department
        self.designation = designation

    def __str__(self):
        return (f"Employee(ID={self.employee_id}, Name={self.name}, Email={self.email}, "
                f"Phone={self.phone}, Department={self.department}, Designation={self.designation})")
