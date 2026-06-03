from role import Role
from exceptions import InvalidCustomerException  # Usada para validar o cliente/usuário

class User:
    def __init__(self, user_id: int, name: str, email: str, password: str, role: Role):
        if "@" not in email:
            raise InvalidCustomerException("Email inválido. Deve conter '@'.")
        if password is None or len(password) < 6:
            raise InvalidCustomerException("Senha inválida. Insira uma senha com mais de 6 caracteres.")

        self._id = user_id
        self._name = name
        self._email = email
        self.__password = password
        self._role = role

    @property
    def id(self) -> int:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, name: str):
        self._name = name

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, email: str):
        if "@" not in email:
            raise InvalidCustomerException("Email inválido. Deve conter '@'.")
        self._email = email

    @property
    def role(self) -> Role:
        return self._role

    def set_password(self, password: str):
        if password is None or len(password) < 6:
            raise InvalidCustomerException("Senha inválida. Insira uma senha com mais de 6 caracteres.")
        self.__password = password

    def check_password(self, input_password: str) -> bool:
        return self.__password == input_password

    def __str__(self) -> str:
        return f"User{{id={self._id}, name='{self._name}', email='{self._email}', role={self._role.name}}}"