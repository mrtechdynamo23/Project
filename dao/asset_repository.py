from abc import ABC, abstractmethod


class AssetRepository(ABC):

    @abstractmethod
    def add_employee(self, employee):
        pass

    @abstractmethod
    def update_employee(self, employee):
        pass

    @abstractmethod
    def delete_employee(self, employee_id: int):
        pass

    @abstractmethod
    def get_employee_by_id(self, employee_id: int):
        pass

    @abstractmethod
    def add_vendor(self, vendor):
        pass

    @abstractmethod
    def update_vendor(self, vendor):
        pass

    @abstractmethod
    def delete_vendor(self, vendor_id: int):
        pass

    @abstractmethod
    def get_vendor_by_id(self, vendor_id: int):
        pass

    @abstractmethod
    def add_asset(self, asset):
        pass

    @abstractmethod
    def update_asset_status(self, asset_id: int, asset_status: str):
        pass

    @abstractmethod
    def get_assets_by_vendor(self, vendor_id: int):
        pass

    @abstractmethod
    def get_asset_by_id(self, asset_id: int):
        pass

    @abstractmethod
    def schedule_maintenance(self, maintenance):
        pass

    @abstractmethod
    def update_maintenance_status(self, maintenance_id: int, maintenance_status: str):
        pass

    @abstractmethod
    def get_maintenances_by_asset(self, asset_id: int):
        pass

    @abstractmethod
    def allocate_asset(self, allocation):
        pass

    @abstractmethod
    def update_allocation_status(self, allocation_id: int, allocation_status: str):
        pass

    @abstractmethod
    def get_allocations_by_employee(self, employee_id: int):
        pass

    @abstractmethod
    def get_all_allocations(self):
        pass
