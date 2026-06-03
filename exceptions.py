"""
Exceções personalizadas para o sistema de e-commerce de pão.
"""


class PaoBreadException(Exception):
    """Exceção base para o sistema de pão."""
    pass


class InvalidProductException(PaoBreadException):
    """Lançada quando um produto é inválido."""
    pass


class InvalidCustomerException(PaoBreadException):
    """Lançada quando um cliente é inválido."""
    pass


class InvalidUserException(PaoBreadException):
    """Lançada quando um usuário é inválido."""
    pass


class InvalidOrderException(PaoBreadException):
    """Lançada quando um pedido é inválido."""
    pass


class InvalidBasketException(PaoBreadException):
    """Lançada quando há erro na cesta."""
    pass


class InvalidOrderItemException(PaoBreadException):
    """Lançada quando um item do pedido é inválido."""
    pass


class InsufficientInventoryException(PaoBreadException):
    """Lançada quando não há estoque suficiente."""
    pass


class ProductNotAvailableException(PaoBreadException):
    """Lançada quando um produto não está disponível."""
    pass


class EmptyBasketException(PaoBreadException):
    """Lançada quando tenta finalizar um pedido com cesta vazia."""
    pass
