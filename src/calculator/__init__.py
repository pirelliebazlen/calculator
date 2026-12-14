""" Calculator methods """
import math

__version__ = "0.2.0"
__all__ = ["add", "sub", "mul", "div","sin", "racineCarree"]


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

def racineCarree(nb: float) -> float:
     if nb < 0:
	raise ValueError("La racine carrée d'un nombre négatif est impossible.")
	
     return math.sqrt(nb)

def sin(nb: float):
    return math.sin(nb)

def cos(nb: floar):
    return math.cos(nb)