from typing import List
from customer import Customer
from order_item import OrderItem
from product import Product
from exceptions import ProductNotAvailableException

class Basket:
    def __init__(self, customer: Customer):
        self._customer = customer
        self._items: List[OrderItem] = []

    def add_item(self, product: Product, quantity: int):
        if not product.available:
            raise ProductNotAvailableException(f"O produto {product.name} não está disponível.")

        for item in self._items:
            if item.product.id == product.id:
                item.quantity = item.quantity + quantity
                print(f"Updated quantity for: {product.name}")
                return
        self._items.append(OrderItem(product, quantity))
        print(f"Added to basket: {product.name}")

    def remove_item(self, product_id: int):
        for i, item in enumerate(self._items):
            if item.product.id == product_id:
                print(f"Removed item: {item.product.name}")
                self._items.pop(i)
                return
        print("Product not found in basket.")

    def clear(self):
        self._items.clear()
        print("Basket cleared")

    @property
    def items(self) -> List[OrderItem]:
        return self._items

    @property
    def customer(self) -> Customer:
        return self._customer

    def is_empty(self) -> bool:
        return len(self._items) == 0

    @property
    def total(self) -> float:
        total = 0.0
        for item in self._items:
            total += item.subtotal
        return total

    def __str__(self) -> str:
        lines = [f"Basket for: {self._customer.name}"]
        for item in self._items:
            lines.append(f"  - {item}")
        lines.append(f"Total: R${self.total:.2f}")
        return "\n".join(lines)