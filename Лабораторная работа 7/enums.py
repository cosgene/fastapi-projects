from enum import Enum


class OrderStatus(str, Enum):
    created = "сформирован"
    assembling = "собирается"
    shipped = "отправлен"
    delivered = "доставлен"
    cancelled = "отменён"
