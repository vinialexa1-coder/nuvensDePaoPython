from typing import List
from customer import Customer
from order_item import OrderItem
from order_status import OrderStatus
from exceptions import EmptyBasketException, InvalidOrderException

class Order:
    def __init__(self, order_id: int, customer: Customer, items: List[OrderItem]):
        if not items or len(items) == 0:
            raise EmptyBasketException("Não é possível criar um pedido com o carrinho vazio.")
        
        self._id = order_id
        self._customer = customer
        self._items = list(items)
        self._status = OrderStatus.PENDING
        self._total = self._calculate_total()

    @property
    def id(self) -> int:
        return self._id

    @property
    def customer(self) -> Customer:
        return self._customer

    @property
    def items(self) -> List[OrderItem]:
        return self._items

    @property
    def status(self) -> OrderStatus:
        return self._status

    @property
    def total(self) -> float:
        return self._total

    def advance_status(self):
        match self._status:
            case OrderStatus.PENDING:
                self._status = OrderStatus.CONFIRMED
                print(f"Order #{self._id} confirmed.")
            case OrderStatus.CONFIRMED:
                self._status = OrderStatus.DELIVERED
                print(f"Order #{self._id} delivered.")
            case OrderStatus.DELIVERED:
                self._status = OrderStatus.FINISHED
                print(f"Order #{self._id} is finished with success.")
            case OrderStatus.CANCELLED:
                print(f"Order #{self._id} is cancelled and cannot be updated.")
            case OrderStatus.FINISHED:
                print(f"Order #{self._id} is finished with success.")

    def cancel(self):
        if self._status == OrderStatus.DELIVERED or self._status == OrderStatus.FINISHED:
            raise InvalidOrderException("Cannot cancel an already delivered or finished order.")
        self._status = OrderStatus.CANCELLED
        print(f"Order #{self._id} cancelled.")

    def _calculate_total(self) -> float:
        return sum(item.subtotal for item in self._items)

    def __str__(self) -> str:
        lines = [f"Order #{self._id} | Customer: {self._customer.name} | Status: {self._status.name}"]
        for item in self._items:
            lines.append(f"  - {item}")
        lines.append(f"  Total: R${self._total:.2f}")
        return "\n".join(lines)