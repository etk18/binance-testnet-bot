from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    try:
        logger.info(f"Preparing {order_type} {side} order for {quantity} {symbol}")
        
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity
        }

        # 1. Handle Standard Orders (MARKET & LIMIT)
        if order_type in ['MARKET', 'LIMIT']:
            if order_type == 'LIMIT':
                params['price'] = price
                params['timeInForce'] = 'GTC'
                
            response = client.futures_create_order(**params)
            logger.info(f"Order Success! ID: {response.get('orderId')}, Status: {response.get('status')}, Executed Qty: {response.get('executedQty')}")
            return response

        # 2. Handle Algo Orders (STOP) - Bypassing the library wrapper for the new API
        elif order_type == 'STOP':
            params['price'] = price
            params['timeInForce'] = 'GTC'
            params['triggerPrice'] = stop_price 
            params['algoType'] = 'CONDITIONAL' # Binance strictly requires this for algo orders
            
            # Fix: The underlying requests.Session expects lowercase method names ('post')
            response = client._request_futures_api('post', 'algoOrder', signed=True, data=params)
            
            logger.info(f"Algo Order Success! ID: {response.get('algoId')}, Status: {response.get('algoStatus')}, Trigger Price: {response.get('triggerPrice')}")
            return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.status_code} - {e.message}")
    except BinanceRequestException as e:
        logger.error(f"Network Error: {e}")
    except Exception as e:
        logger.error(f"Unexpected Error: {e}")