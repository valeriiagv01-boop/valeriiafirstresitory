"""Module for strøm beregning."""
from math import sqrt

def beregn_total_strom(retning1: float, retning2: float) -> float:
    """Returner total strøm basert på strøm i to retninger.

    Verdien beregnes ved hjelp av euklidsk distanseformel.
    """
    return sqrt(retning1 ** 2 + retning2 ** 2)
