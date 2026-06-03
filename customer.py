from user import User
from role import Role
from exceptions import InvalidCustomerException


class Customer(User):
    def __init__(self, user_id: int, name: str, email: str, password: str, phone: str, address: str):
        if not phone or not isinstance(phone, str):
            raise InvalidCustomerException("Phone must be a non-empty string.")
        if not address or not isinstance(address, str):
            raise InvalidCustomerException("Address must be a non-empty string.")
        
        super().__init__(user_id, name, email, password, Role.CUSTOMER)
        self._phone = phone
        self._address = address

    @property
    def phone(self) -> str:
        return self._phone

    @phone.setter
    def phone(self, phone: str):
        if not phone or not isinstance(phone, str):
            raise InvalidCustomerException("Phone must be a non-empty string.")
        self._phone = phone

    @property
    def address(self) -> str:
        return self._address

    @address.setter
    def address(self, address: str):
        if not address or not isinstance(address, str):
            raise InvalidCustomerException("Address must be a non-empty string.")
        self._address = address

    def __str__(self) -> str:
        return f"Customer{{id={self.id}, name='{self.name}', phone='{self._phone}', address='{self._address}'}}"