"""Remote interface definition for Product (translated from Product.java)."""

from abc import ABC, abstractmethod


class Product(ABC):
    """Abstract base class equivalent to the Java RMI Product Remote interface."""

    @abstractmethod
    def get_name(self) -> str:
        """Return the product name (equivalent to getName())."""
        raise NotImplementedError

    @abstractmethod
    def get_description(self) -> str:
        """Return the product description (equivalent to getDescription())."""
        raise NotImplementedError

    @abstractmethod
    def get_price(self) -> float:
        """Return the product price (equivalent to getPrice())."""
        raise NotImplementedError
