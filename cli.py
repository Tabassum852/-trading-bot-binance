"""
Trading Bot CLI — Binance Futures Testnet
Usage examples:
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
  python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.1 --price 2000
  python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.01 --price 80000
"""

import argparse
import os
import sys

from bot.client import BinanceClient, BinanceClientError
from bot.logging_config import setup_logger
from bot.orders import (
    place_limit_order,
    place_market_order,
    place_stop_market_order,
    print_order_response,
    print_order_summary,
)
from bot.validators import (
    ValidationError,
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)

logger = setup_logger("cli")


def get_credentials():
    """Get API credentials from env vars or prompt user."""
    api_key = os.environ.get("BINANCE_API_KEY", "").strip()
    api_secret = os.environ.get("BINANCE_API_SECRET", "").strip()

    if not api_key:
        print("\n🔑 Enter your Binance Futures Testnet API Key")
        print("   (Get it from: https://testnet.binancefuture.com → API Key tab)")
        api_key = input("   API Key    : ").strip()

    if not api_secret:
        api_secret = input("   API Secret : ").strip()

    if not api_key or not api_secret:
        print("\n❌ API Key and Secret are required!")
        sys.exit(1)

    return api_key, api_secret


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="🤖 Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Market Buy:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

  Limit Sell:
    python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.1 --price 2000

  Stop Market:
    python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.01 --price 80000
        """
    )
    parser.add_argument("--symbol",   required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side",     required=True, help="BUY or SELL")
    parser.add_argument("--type",     required=True, dest="order_type", help="MARKET / LIMIT / STOP_MARKET")
    parser.add_argument("--quantity", required=True, help="Order quantity e.g. 0.01")
    parser.add_argument("--price",    required=False, default=None, help="Price (required for LIMIT/STOP_MARKET)")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    print("\n🤖 Binance Futures Testnet Trading Bot")
    print("-" * 40)

    # --- Validate inputs ---
    try:
        symbol     = validate_symbol(args.symbol)
        side       = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity   = validate_quantity(args.quantity)
        price      = validate_price(args.price, order_type)
    except ValidationError as e:
        print(f"\n❌ Validation Error: {e}")
        logger.error(f"Validation failed: {e}")
        sys.exit(1)

    # --- Get credentials ---
    api_key, api_secret = get_credentials()

    # --- Init client ---
    client = BinanceClient(api_key, api_secret)

    # --- Connectivity check ---
    print("\n🔗 Checking connection to Binance Testnet...")
    if not client.ping():
        print("❌ Cannot reach Binance Testnet. Check your internet connection.")
        logger.error("Ping to Binance Testnet failed.")
        sys.exit(1)
    print("✅ Connected!\n")

    # --- Print summary ---
    print_order_summary(symbol, side, order_type, quantity, price)

    confirm = input("\n  Confirm order? (yes/no): ").strip().lower()
    if confirm not in ("yes", "y"):
        print("  ❌ Order cancelled by user.")
        logger.info("Order cancelled by user.")
        sys.exit(0)

    # --- Place order ---
    try:
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        elif order_type == "LIMIT":
            response = place_limit_order(client, symbol, side, quantity, price)
        elif order_type == "STOP_MARKET":
            response = place_stop_market_order(client, symbol, side, quantity, price)
        else:
            print(f"❌ Unsupported order type: {order_type}")
            sys.exit(1)

        print_order_response(response)
        print("\n  🎉 Order placed successfully!\n")
        logger.info(f"Order SUCCESS: {response}")

    except BinanceClientError as e:
        print(f"\n  ❌ API Error: {e}\n")
        logger.error(f"Order FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n  ❌ Unexpected error: {e}\n")
        logger.exception(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
