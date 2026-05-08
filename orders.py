from typing import Optional

from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger("orders")


def place_market_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    quantity: float,
) -> dict:
    """Place a MARKET order."""
    logger.info(f"MARKET order | {side} {quantity} {symbol}")
    return client.place_order(
        symbol=symbol,
        side=side,
        order_type="MARKET",
        quantity=quantity,
    )


def place_limit_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    quantity: float,
    price: float,
    time_in_force: str = "GTC",
) -> dict:
    """Place a LIMIT order."""
    logger.info(f"LIMIT order | {side} {quantity} {symbol} @ {price}")
    return client.place_order(
        symbol=symbol,
        side=side,
        order_type="LIMIT",
        quantity=quantity,
        price=price,
        time_in_force=time_in_force,
    )


def place_stop_market_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    quantity: float,
    stop_price: float,
) -> dict:
    """Place a STOP_MARKET order (bonus order type)."""
    logger.info(f"STOP_MARKET order | {side} {quantity} {symbol} stop@{stop_price}")
    return client.place_order(
        symbol=symbol,
        side=side,
        order_type="STOP_MARKET",
        quantity=quantity,
        stop_price=stop_price,
    )


def print_order_summary(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float]):
    """Print a clean summary of what we're about to place."""
    print("\n" + "=" * 50)
    print("  📋  ORDER REQUEST SUMMARY")
    print("=" * 50)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    print("=" * 50)


def print_order_response(response: dict):
    """Print parsed order response in a clean format."""
    print("\n" + "=" * 50)
    print("  ✅  ORDER RESPONSE")
    print("=" * 50)
    print(f"  Order ID   : {response.get('orderId', 'N/A')}")
    print(f"  Symbol     : {response.get('symbol', 'N/A')}")
    print(f"  Status     : {response.get('status', 'N/A')}")
    print(f"  Side       : {response.get('side', 'N/A')}")
    print(f"  Type       : {response.get('type', 'N/A')}")
    print(f"  Quantity   : {response.get('origQty', 'N/A')}")
    print(f"  Executed   : {response.get('executedQty', 'N/A')}")
    avg_price = response.get('avgPrice') or response.get('price', 'N/A')
    print(f"  Avg Price  : {avg_price}")
    print(f"  Time       : {response.get('updateTime', 'N/A')}")
    print("=" * 50)
