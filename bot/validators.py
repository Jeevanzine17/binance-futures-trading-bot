from decimal import Decimal, ROUND_DOWN

def validate_side(side: str):
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side


def validate_order_type(order_type: str):
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT", "STOP"]:
        raise ValueError("Order type must be MARKET, LIMIT or STOP")
    return order_type


def validate_symbol(client, symbol: str):
    exchange_info = client.get_exchange_info()
    symbols = [s["symbol"] for s in exchange_info["symbols"]]

    if symbol not in symbols:
        raise ValueError(f"Invalid symbol: {symbol}")

    return symbol


def adjust_precision(value, step_size):
    return float(
        Decimal(value).quantize(
            Decimal(step_size),
            rounding=ROUND_DOWN
        )
    )


def validate_quantity_price(client, symbol, quantity, price=None):
    exchange_info = client.get_exchange_info()

    symbol_info = next(
        s for s in exchange_info["symbols"] if s["symbol"] == symbol
    )

    lot_size_filter = next(
        f for f in symbol_info["filters"] if f["filterType"] == "LOT_SIZE"
    )

    step_size = lot_size_filter["stepSize"]

    quantity = adjust_precision(quantity, step_size)

    if price:
        price_filter = next(
            f for f in symbol_info["filters"] if f["filterType"] == "PRICE_FILTER"
        )
        tick_size = price_filter["tickSize"]
        price = adjust_precision(price, tick_size)

    return quantity, price