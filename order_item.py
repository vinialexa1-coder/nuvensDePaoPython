from product import Product
from exceptions import InvalidOrderItemException

class OrderItem:
    def __init__(self, product: Product, quantity: int):
        if quantity <= 0:
            raise InvalidOrderItemException("Quantity must be greater than zero.")
        self._product = product
        self._quantity = quantity

    @property
    def product(self) -> Product:
        return self._product

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, quantity: int):
        if quantity <= 0:
            raise InvalidOrderItemException("Invalid quantity.")
        self._quantity = quantity

    @property
    def subtotal(self) -> float:
        return self._product.price * self._quantity

    def __str__(self) -> str:
        return f"OrderItem{{product='{self._product.name}', quantity={self._quantity}, subtotal=R${self.subtotal:.2f}}}"