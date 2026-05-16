class AssetClosureException(Exception):
    def __init__(self, message="Asset operation not permitted"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return self.message
