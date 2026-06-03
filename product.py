from exceptions import InvalidProductException

class Product:
    def __init__(self, product_id: int, name: str, description: str, price: float):
        # Validações baseadas nos testes do seu main.py
        if product_id <= 0:
            raise InvalidProductException("ID do produto deve ser maior que zero.")
        if not name or not name.strip():
            raise InvalidProductException("O nome do produto não pode ser vazio.")
        if price < 0:
            raise InvalidProductException("O preço do produto não pode ser negativo.")

        self._id = product_id
        self._name = name
        self._description = description
        self._price = price
        self._available = True

    @property
    def id(self) -> int:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, name: str):
        if not name or not name.strip():
            raise InvalidProductException("O nome do produto não pode ser vazio.")
        self._name = name

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, description: str):
        self._description = description

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, price: float):
        if price < 0:
            raise InvalidProductException("O preço do produto não pode ser negativo.")
        self._price = price

    @property
    def available(self) -> bool:
        return self._available

    @available.setter
    def available(self, available: bool):
        self._available = available

    def __str__(self) -> str:
        status = "Yes" if self._available else "No"
        return f"Product{{id={self._id}, name='{self._name}', price=R${self._price:.2f}, available={status}}}"