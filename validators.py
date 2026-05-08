from typing import Optional

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_MARKET"}

KNOWN_SYMBOLS = [
    "BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT",
    "XRPUSDT", "DOGEUSDT", "ADAUSDT", "MATICUSDT"
]


class ValidationError(Exception):
    pass


def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if not symbol.isalpha():
        raise ValidationError(f"Symbol '{symbol}' is invalid. Use alphanumeric only e.g. BTCUSDT")
    if symbol not in KNOWN_SYMBOLS:
        print(f"  ⚠️  Warning: '{symbol}' is not in common symbols list. Proceeding anyway.")
    return symbol


def validate_side(side: str) -> str:
    side = side.upper().strip()
    if side not in VALID_SIDES:
        raise ValidationError(f"Side must be BUY or SELL. Got: '{side}'")
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper().strip()
    if order_type not in VALID_ORDER_TYPES:
        raise ValidationError(f"Order type must be one of {VALID_ORDER_TYPES}. Got: '{order_type}'")
    return order_type


def validate_quantity(quantity: str) -> float:
    try:
        qty = float(quantity)
    except ValueError:
        raise ValidationError(f"Quantity must be a number. Got: '{quantity}'")
    if qty <= 0:
        raise ValidationError(f"Quantity must be greater than 0. Got: {qty}")
    return qty


def validate_price(price: Optional[str], order_type: str) -> Optional[float]:
    if order_type == "MARKET":
        if price is not None:
            print("  ⚠️  Price is ignored for MARKET orders.")
        return None

    if order_type in ("LIMIT", "STOP_MARKET"):
        if price is None:
            raise ValidationError(f"Price is required for {order_type} orders.")
        try:
            p = float(price)
        except ValueError:
            raise ValidationError(f"Price must be a number. Got: '{price}'")
        if p <= 0:
            raise ValidationError(f"Price must be greater than 0. Got: {p}")
        return p

    return None
