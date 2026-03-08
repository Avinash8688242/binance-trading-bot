import argparse
import os

from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import *
from bot.logging_config import setup_logger


def main():

    setup_logger()

    load_dotenv()

    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.quantity)
    price = validate_price(args.price, order_type)

    client = BinanceFuturesClient(api_key, api_secret).get_client()

    order_service = OrderService(client)

    if order_type == "MARKET":

        order = order_service.place_market_order(
            symbol, side, quantity
        )

    else:

        order = order_service.place_limit_order(
            symbol, side, quantity, price
        )

    print("\nOrder Response")
    print("Order ID:", order.get("orderId"))
    print("Status:", order.get("status"))
    print("Executed Qty:", order.get("executedQty"))


if __name__ == "__main__":
    main()