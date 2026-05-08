import hashlib
import hmac
import time
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests

from bot.logging_config import setup_logger

BASE_URL = "https://testnet.binancefuture.com"
logger = setup_logger("client")


class BinanceClientError(Exception):
    pass


class BinanceClient:
    """Thin wrapper around Binance Futures Testnet REST API."""

    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded",
        })

    # ------------------------------------------------------------------ #
    #  Internal helpers                                                    #
    # ------------------------------------------------------------------ #

    def _sign(self, params: Dict[str, Any]) -> Dict[str, Any]:
        query = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def _timestamp(self) -> int:
        return int(time.time() * 1000)

    def _get(self, path: str, params: Optional[Dict] = None, signed: bool = False):
        params = params or {}
        if signed:
            params["timestamp"] = self._timestamp()
            params = self._sign(params)
        url = BASE_URL + path
        logger.debug(f"GET {url} | params: {params}")
        try:
            resp = self.session.get(url, params=params, timeout=10)
            return self._handle(resp)
        except requests.exceptions.ConnectionError:
            raise BinanceClientError("Network error: cannot reach Binance Testnet. Check your internet.")
        except requests.exceptions.Timeout:
            raise BinanceClientError("Request timed out. Binance Testnet may be slow.")

    def _post(self, path: str, params: Dict[str, Any], signed: bool = True):
        if signed:
            params["timestamp"] = self._timestamp()
            params = self._sign(params)
        url = BASE_URL + path
        logger.debug(f"POST {url} | body: {params}")
        try:
            resp = self.session.post(url, data=params, timeout=10)
            return self._handle(resp)
        except requests.exceptions.ConnectionError:
            raise BinanceClientError("Network error: cannot reach Binance Testnet. Check your internet.")
        except requests.exceptions.Timeout:
            raise BinanceClientError("Request timed out. Binance Testnet may be slow.")

    def _handle(self, resp: requests.Response) -> Dict:
        logger.debug(f"Response {resp.status_code}: {resp.text[:500]}")
        try:
            data = resp.json()
        except Exception:
            raise BinanceClientError(f"Non-JSON response from API: {resp.text[:200]}")

        if resp.status_code != 200:
            code = data.get("code", resp.status_code)
            msg = data.get("msg", "Unknown error")
            logger.error(f"API error {code}: {msg}")
            raise BinanceClientError(f"API error {code}: {msg}")

        return data

    # ------------------------------------------------------------------ #
    #  Public methods                                                      #
    # ------------------------------------------------------------------ #

    def ping(self) -> bool:
        """Check connectivity to the testnet."""
        try:
            self._get("/fapi/v1/ping")
            return True
        except BinanceClientError:
            return False

    def get_account(self) -> Dict:
        return self._get("/fapi/v2/account", signed=True)

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        stop_price: Optional[float] = None,
        time_in_force: str = "GTC",
    ) -> Dict:
        params: Dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = time_in_force

        if order_type == "STOP_MARKET" and stop_price:
            params["stopPrice"] = stop_price

        logger.info(f"Placing order: {params}")
        result = self._post("/fapi/v1/order", params)
        logger.info(f"Order placed successfully: orderId={result.get('orderId')}")
        return result
