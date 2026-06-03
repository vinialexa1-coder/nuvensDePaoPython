from user import User
from role import Role
from exceptions import InvalidUserException


class Admin(User):
    def __init__(self, user_id: int, name: str, email: str, password: str):
        super().__init__(user_id, name, email, password, Role.ADMIN)

    def add_product(self, product_id: int):
        if not isinstance(product_id, int) or product_id <= 0:
            raise InvalidUserException("Product ID must be a positive integer.")
        print(f"User {self.name} added product ID: #{product_id}")

    def remove_product(self, product_id: int):
        if not isinstance(product_id, int) or product_id <= 0:
            raise InvalidUserException("Product ID must be a positive integer.")
        print(f"User {self.name} removed product ID: #{product_id}")

    def approve_order(self, order_id: int):
        if not isinstance(order_id, int) or order_id <= 0:
            raise InvalidUserException("Order ID must be a positive integer.")
        print(f"User {self.name} approved order ID: #{order_id}")

    def cancel_order(self, order_id: int):
        if not isinstance(order_id, int) or order_id <= 0:
            raise InvalidUserException("Order ID must be a positive integer.")
        print(f"User {self.name} canceled order ID: #{order_id}")

    def __str__(self) -> str:
        return f"Admin{{id={self.id}, name='{self.name}', email='{self.email}'}}"