
from dataclasses import dataclass


@dataclass
class Product:
    product_id: str
    name: str
    category: str
    price: float
    stock: int

    def display(self):
        return (
            f"{self.product_id} | {self.name} | "
            f"{self.category} | Rs.{self.price:.2f} | "
            f"Stock: {self.stock}"
        )