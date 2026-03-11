class InventoryTracker:
    def __init__(self):
        self.inventory = {}
    
    def add_item(self, item, quantity):
        self.inventory[item] = quantity
    
    def checkStockLevel(self, item):
        return self.inventory.get(item, 0)

    def alertLowStock(self, item, threshold=10):
        current = self.inventory.get(item, 0)
        if current <= threshold:
            return f"ALERT: {item} is low ({current} remaining)"
        return f"{item} stock OK ({current} units)"