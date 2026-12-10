""" Calculator methods """
import math

__version__ = "0.1.0"
__all__ = ["add", "sub", "mul", "div", "sin"]


def add(a: float, b: float) -> float:
    """ The Add method """
    return a + b


def sub(a: float, b: float) -> float:
    """ The sub methods """
    return a - b


def mul(a: float, b: float) -> float:
    """ The mul method """
    return a * b

def div(a: float, b: float) -> float:
    """ The div method """
    if b == 0:
        raise ZeroDivisionError("Division par zéro impossible.")

    return a / b

def sin(nb: float):
    return math.sin(nb)
	