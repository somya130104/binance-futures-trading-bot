from binance.enums import TIME_IN_FORCE_GTC

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    """
    Handles Market and Limit orders for USDT-M Futures
    """
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": float(quantity),
    }

    if order_type.upper() == "LIMIT":
        if not price:
            raise ValueError("Price is required for LIMIT orders.")
        params["price"] = str(price)
        params["timeInForce"] = TIME_IN_FORCE_GTC

    try:
        # placing futures order
        response = client.futures_create_order(**params)
        return response
    except Exception as e:
        raise e
