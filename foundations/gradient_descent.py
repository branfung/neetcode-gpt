class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places

        def get_derivative(x: int) -> float:
            return 2 * x

        x = init

        for _ in range(iterations):
            y_i = get_derivative(x)
            x = x - (learning_rate * y_i)
        
        return round(x, 5)
    
