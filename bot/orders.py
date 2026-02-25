from binance.enums import *

def place_market_order(client, symbol, side, quantity):
    return client.create_order(
        symbol=symbol,
        side=side,
        type=ORDER_TYPE_MARKET,
        quantity=quantity
    )


def place_limit_order(client, symbol, side, quantity, price):
    return client.create_order(
        symbol=symbol,
        side=side,
        type=ORDER_TYPE_LIMIT,
        timeInForce=TIME_IN_FORCE_GTC,
        quantity=quantity,
        price=price
    )


def place_stop_limit_order(client, symbol, side, quantity, price, stop_price):
    return client.create_order(
        symbol=symbol,
        side=side,
        type=FUTURE_ORDER_TYPE_STOP,
        timeInForce=TIME_IN_FORCE_GTC,
        quantity=quantity,
        price=price,
        stopPrice=stop_price
    )