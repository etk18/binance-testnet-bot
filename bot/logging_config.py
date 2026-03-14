# bot/logging_config.py 
import logging

def setup_logger():
    logger = logging.getLogger("TradingBot")
    logger.setLevel(logging.DEBUG)
    
    # Create file handler for detailed logs
    fh = logging.FileHandler("trading_bot.log")
    fh.setLevel(logging.DEBUG)
    
    # Create console handler for clear user output
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    
    # Format
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    fh.setFormatter(formatter)
    ch.setFormatter(formatter)
    
    logger.addHandler(fh)
    logger.addHandler(ch)
    
    return logger

logger = setup_logger()