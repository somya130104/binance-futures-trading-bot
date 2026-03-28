import argparse
import sys
import os
from dotenv import load_dotenv

# Optional: Using questionary for the enhanced CLI bonus
try:
    import questionary
    HAS_QUESTIONARY = True
except ImportError:
    HAS_QUESTIONARY = False

from bot.client import BinanceTestnetClient
from bot.orders import place_futures_order
from bot.logging_config import setup_logging

logger = setup_logging()

def interactive_prompt():
    if not HAS_QUESTIONARY:
        print("Please run with CLI arguments or install 'questionary' for the interactive menu.")
        sys.exit(1)

    print("\n🚀 Welcome to Binance Futures Testnet interactive bot!\n")
    
    symbol = questionary.text("Enter trading symbol (e.g. BTCUSDT):").ask()
    if not symbol: sys.exit(0)

    side = questionary.select("Select order side:", choices=["BUY", "SELL"]).ask()
    if not side: sys.exit(0)

    order_type = questionary.select("Select order type:", choices=["MARKET", "LIMIT"]).ask()
    if not order_type: sys.exit(0)

    qty_str = questionary.text("Enter quantity:").ask()
    if not qty_str: sys.exit(0)
    
    try:
        qty = float(qty_str)
    except ValueError:
        print("Invalid quantity. Must be a number.")
        sys.exit(1)

    price = None
    if order_type == "LIMIT":
        price_str = questionary.text("Enter price for LIMIT order:").ask()
        if not price_str: sys.exit(0)
        try:
            price = float(price_str)
        except ValueError:
            print("Invalid price. Must be a number.")
            sys.exit(1)

    return argparse.Namespace(
        symbol=symbol,
        side=side,
        type=order_type,
        qty=qty,
        price=price
    )

def main():
    load_dotenv()
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Bot")
    parser.add_argument("--symbol", help="e.g. BTCUSDT")
    parser.add_argument("--side", choices=["BUY", "SELL"])
    parser.add_argument("--type", choices=["MARKET", "LIMIT"])
    parser.add_argument("--qty", type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")
    
    args = parser.parse_args()

    # If no arguments provided, launch interactive prompt (bonus)
    if not args.symbol and not args.side and not args.type and not args.qty:
        args = interactive_prompt()
    elif not all([args.symbol, args.side, args.type, args.qty]):
        parser.error("If running via CLI args, --symbol, --side, --type, and --qty are all required.")

    if args.type == "LIMIT" and args.price is None:
        print("Error: --price is required for LIMIT orders.")
        sys.exit(1)

    API_KEY = os.getenv("BINANCE_TESTNET_API_KEY")
    API_SECRET = os.getenv("BINANCE_TESTNET_API_SECRET")

    if not API_KEY or not API_SECRET:
        print("Error: Missing API credentials. Please set them in your .env file.")
        logger.error("Missing API credentials.")
        sys.exit(1)

    try:
        bot_client = BinanceTestnetClient(API_KEY, API_SECRET)
        logger.info(f"Attempting {args.type} {args.side} order for {args.symbol.upper()} | Qty: {args.qty} | Price: {args.price}")
        
        # Test connection first
        bot_client.test_connection()

        order = place_futures_order(
            bot_client.client, args.symbol, args.side, args.type, args.qty, args.price
        )
        
        logger.info(f"SUCCESS: OrderID {order.get('orderId')} | Status: {order.get('status')}")
        print("\n--- Order Details ---")
        print(f"ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Qty: {order.get('executedQty')}")
        avg_price = order.get('avgPrice')
        if not avg_price or float(avg_price) == 0:
            avg_price = args.price if args.price else "Market"
        print(f"Avg Price: {avg_price}")
        print("---------------------\n")

    except Exception as e:
        logger.error(f"FAILED: {str(e)}")
        print(f"\n❌ Error: {e}\n")

if __name__ == "__main__":
    main()
