import argparse

from bot.client import BinanceClient # type: ignore
from bot.logging_config import setup_logging # type: ignore
from bot.orders import OrderService # type: ignore
from bot.validators import ( # type: ignore
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
)


def main():

    setup_logging()

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:

        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol   : {args.symbol.upper()}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {quantity}")

        if order_type == "LIMIT":
            print(f"Price    : {price}")

        client = BinanceClient().futures_client()

        service = OrderService(client)

        result = service.place_order(
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        print("\n========== ORDER RESPONSE ==========")
        print("Order ID      :", result.get("orderId"))
        print("Status        :", result.get("status"))
        print("Executed Qty  :", result.get("executedQty"))
        print("Average Price :", result.get("avgPrice"))
        print("\n✅ Order placed successfully.")

    except Exception as e:

        print("\n❌ Order failed")
        print(e)


if __name__ == "__main__":
    main()