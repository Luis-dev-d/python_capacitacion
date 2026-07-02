from dataclasses import dataclass


@dataclass
class Order:
    id: int
    items: list[str]
    total: float
    # total: int

    def __eq__(self, other):
        return self.total == other.total

    def get_total_with_tax(self, tax_rate: float = 0.16) -> float:
        return round(self.total * (1 + tax_rate), 2)
