class InvalidCostException(Exception):
    def __init__(self, message="Invalid cost provided"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return self.message
