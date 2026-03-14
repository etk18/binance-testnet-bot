# bot/validators.py

def validate_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()
    if not symbol.isalnum() or len(symbol) < 5:
        raise ValueError(f"Invalid symbol format '{symbol}'. Use standard pairs like BTCUSDT.")
    return symbol

def validate_side(side: str) -> str:
    side = side.strip().upper()
    if side not in ['BUY', 'SELL']:
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.strip().upper()
    # Added STOP to the allowed types
    if order_type not in ['MARKET', 'LIMIT', 'STOP']:
        raise ValueError(f"Invalid order type '{order_type}'. Must be MARKET, LIMIT, or STOP.")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")
    return quantity

def validate_price(price: float, order_type: str) -> float:
    # Both LIMIT and STOP orders require a limit price
    if order_type in ['LIMIT', 'STOP']:
        if price is None or price <= 0:
            raise ValueError(f"A valid positive price is required for {order_type} orders.")
    return price

def validate_stop_price(stop_price: float, order_type: str) -> float:
    # Only validate stop_price if the order is a STOP order
    if order_type == 'STOP':
        if stop_price is None or stop_price <= 0:
            raise ValueError("A valid positive stop price (trigger price) is required for STOP orders.")
    return stop_price