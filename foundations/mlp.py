import numpy as np
from numpy.typing import NDArray
from typing import List


class Solution:
    def forward(self, x: NDArray[np.float64], weights: List[NDArray[np.float64]], biases: List[NDArray[np.float64]]) -> NDArray[np.float64]:
        # x: 1D input array
        # weights: list of 2D weight matrices
        # biases: list of 1D bias vectors
        # Apply ReLU after each hidden layer, no activation on output layer
        # return np.round(your_answer, 5)
        
        h = x
        for i in range(len(weights)):
            zi = (h @ weights[i]) + biases[i]
            
            if len(weights) - 1 == i:
                # output layer
                h = zi
            else:
                # hidden layers
                h = np.maximum(0, zi)            
        
        return np.round(h, 5)
