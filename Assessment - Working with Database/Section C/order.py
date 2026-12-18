class Order:
    def __init__(self, order_id, name, amount, status=True):
        self.order_id = order_id
        self.name = name
        self.amount = amount
        self.status = status

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "name": self.name,
            "amount": self.amount,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["order_id"],
            data["name"],
            data["amount"],
            data["status"]
        )
