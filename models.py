"""Lightweight dataclasses representing database entities."""

from dataclasses import dataclass


@dataclass
class Product:
    id: int
    name: str
    category: str
    price: float
    stock: int
    image: str | None
    created_at: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "stock": self.stock,
            "image": self.image,
            "created_at": self.created_at,
        }


@dataclass
class Order:
    id: int
    product_id: int
    quantity: int
    status: str
    created_at: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "product_id": self.product_id,
            "quantity": self.quantity,
            "status": self.status,
            "created_at": self.created_at,
        }
