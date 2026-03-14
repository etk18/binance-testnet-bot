# bot/cli.py
import argparse
import os
import sys
from bot.client import get_binance_client
from bot.orders import place_order
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price, validate_stop_price
from bot.logging_config import logger
from dotenv import load_dotenv

def interactive_prompt():
    print("\n" + "="*40)
    print("🚀 Binance Futures Testnet CLI")
    print("="*40)
    
    try:
        symbol = input("Enter trading pair (e.g., BTCUSDT): ")
        side = input("Enter side (BUY / SELL): ")
        order_type = input("Enter order type (MARKET / LIMIT / STOP): ")
        quantity = float(input("Enter quantity to trade: "))
        
        price = None
        stop_price = None
        
        # Ask for limit price if LIMIT or STOP
        if order_type.strip().upper() in ['LIMIT', 'STOP']:
            price = float(input("Enter limit price: "))
            
        # Ask for trigger price only if STOP
        if order_type.strip().upper() == 'STOP':
            stop_price = float(input("Enter stop price (trigger price): "))
            
        print("-" * 40)
        return symbol, side, order_type, quantity, price, stop_price
    except ValueError:
        logger.error("Invalid number format entered during prompt.")
        sys.exit(1)

def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", type=str, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, choices=['BUY', 'SELL'], help="BUY or SELL")
    parser.add_argument("--type", type=str, dest="order_type", choices=['MARKET', 'LIMIT', 'STOP'], help="MARKET, LIMIT, or STOP")
    parser.add_argument("--quantity", type=float, help="Amount to trade")
    parser.add_argument("--price", type=float, help="Price (Required for LIMIT and STOP orders)")
    parser.add_argument("--stop-price", type=float, help="Trigger Price (Required for STOP orders)")

    args = parser.parse_args()

    if not any(vars(args).values()):
        symbol, side, order_type, quantity, price, stop_price = interactive_prompt()
    else:
        if not all([args.symbol, args.side, args.order_type, args.quantity]):
            logger.error("Missing core arguments. Please provide --symbol, --side, --type, and --quantity.")
            return
        symbol = args.symbol
        side = args.side
        order_type = args.order_type
        quantity = args.quantity
        price = args.price
        stop_price = args.stop_price

    api_key = os.getenv("BINANCE_TESTNET_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_SECRET")

    if not api_key or not api_secret:
        logger.error("API credentials missing. Please set BINANCE_TESTNET_KEY and BINANCE_TESTNET_SECRET.")
        return

    try:
        valid_symbol = validate_symbol(symbol)
        valid_side = validate_side(side)
        valid_type = validate_order_type(order_type)
        valid_qty = validate_quantity(quantity)
        valid_price = validate_price(price, valid_type)
        valid_stop_price = validate_stop_price(stop_price, valid_type)

        client = get_binance_client(api_key, api_secret)
        
        place_order(
            client=client,
            symbol=valid_symbol,
            side=valid_side,
            order_type=valid_type,
            quantity=valid_qty,
            price=valid_price,
            stop_price=valid_stop_price
        )
    except Exception as e:
        logger.error(f"Application halted: {e}")

if __name__ == "__main__":
    main()