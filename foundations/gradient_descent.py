# import sympy 
from sympy import *

class Solution:
     
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
        current_val = init
        for _ in range(iterations):
            # Calculate change based on gradient
            change = learning_rate * (2 * current_val)
            # Update value
            current_val -= change
        return round(current_val, 5)
