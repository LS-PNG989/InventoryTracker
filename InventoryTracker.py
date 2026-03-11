class InventoryTracker:
    def __init__(self):
        self.inventory = {}
    
    def add_item(self, item, quantity):
        self.inventory[item] = quantity
    
    def checkStockLevel(self, item):
        return self.inventory.get(item, 0)