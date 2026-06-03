from enum import Enum

class OrderStatus(Enum):
    PENDING = 1
    CONFIRMED = 2
    DELIVERED = 3
    CANCELLED = 4
    FINISHED = 5