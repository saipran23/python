import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s',
                    
    handlers=[logging.FileHandler('app1.log'), logging.StreamHandler()])

logger = logging.getLogger("ArithmeticLogger")


def add(a, b):
    logger.info(f"Adding {a} and {b}")
    return a + b

def subtract(a, b):
    logger.info(f"Subtracting {b} from {a}")
    return a - b

def multiply(a, b):
    logger.info(f"Multiplying {a} and {b}")
    return a * b

def divide(a, b):
    if b == 0:
        logger.error("Division by zero is not allowed.")
        return None
    logger.info(f"Dividing {a} by {b}")
    return a / b


add(10, 5)
subtract(10, 5)
multiply(10, 5)
divide(10, 5)