import argparse
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type
import bot.logging_config


parser = argparse.ArgumentParser()

parser.add_argument('--symbol', required=True)
parser.add_argument('--side', required=True)
parser.add_argument('--type', required=True)
parser.add_argument('--quantity', required=True)
parser.add_argument('--price', required=False)

args = parser.parse_args()

try:
    symbol = args.symbol.upper()
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = float(args.quantity)

    price = None

    if order_type == 'LIMIT':
        if not args.price:
            raise ValueError("LIMIT order requires price")

        price = float(args.price)

    print("\n===== ORDER SUMMARY =====")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Type: {order_type}")
    print(f"Quantity: {quantity}")

    if price:
        print(f"Price: {price}")

    response = place_order(symbol, side, order_type, quantity, price)

    if response:
        print("\n===== ORDER RESPONSE =====")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")

        print("\nOrder placed successfully")

    else:
        print("Order failed")

except Exception as e:
    print(f"Error: {e}")