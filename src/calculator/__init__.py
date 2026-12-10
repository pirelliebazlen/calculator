""" Calculator methods """

__version__ = "0.1.0"
__all__ = ["add", "sub", "mul", "div", "racineCarree"]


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

def racineCarree(float nb) -> float:
     if nb < 0:
	raise valueError("La racine carrée d'un nombre négatif est impossible.")
	
     return nb ** 0.5
