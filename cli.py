import argparse
import logging
from colorama import Fore, Style, init
from bot.client import BinanceFuturesClient
from bot.orders import (
    place_market_order,
    place_limit_order,
    place_stop_limit_order
)
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_symbol,
    validate_quantity_price
)
from bot.logging_config import setup_logger

init(autoreset=True)


def main():
    setup_logger()
    logger = logging.getLogger(__name__)

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET / LIMIT / STOP")
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT & STOP")
    parser.add_argument("--stop-price", type=float, help="Required for STOP")

    args = parser.parse_args()

    try:
        client = BinanceFuturesClient()

        # Validation
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        symbol = validate_symbol(client, args.symbol)

        quantity, price = validate_quantity_price(
            client,
            symbol,
            args.quantity,
            args.price
        )

        # Order Summary
        print(Fore.CYAN + "\n===== ORDER SUMMARY =====")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")
        if args.stop_price:
            print(f"Stop Price: {args.stop_price}")

        # Place Order
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)

        elif order_type == "LIMIT":
            if not price:
                raise ValueError("LIMIT order requires --price")
            response = place_limit_order(client, symbol, side, quantity, price)

        elif order_type == "STOP":
            if not price or not args.stop_price:
                raise ValueError("STOP order requires --price and --stop-price")
            response = place_stop_limit_order(
                client,
                symbol,
                side,
                quantity,
                price,
                args.stop_price
            )

        else:
            raise ValueError("Unsupported order type")

        # Fetch updated order status
        order_id = response.get("orderId")
        try:
            updated = client.client.futures_get_order(symbol=symbol,orderId=order_id)
        except Exception:
            # Fallback to initial response if immediate fetch fails
            updated = response


        print(Fore.GREEN + "\n✅ ORDER SUCCESS")
        print(f"Order ID: {updated.get('orderId')}")
        print(f"Status: {updated.get('status')}")
        print(f"Executed Qty: {updated.get('executedQty')}")
        print(f"Avg Price: {updated.get('avgPrice')}")

    except Exception as e:
        logger.error(f"Execution failed: {e}")
        print(Fore.RED + f"\n❌ ERROR: {e}")


if __name__ == "__main__":
    main()