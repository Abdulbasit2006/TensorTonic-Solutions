import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    row_size = len(A)
    col_size = len(A[0])
    new_matrix = np.array(A)
    new_matrix = np.reshape(new_matrix,(col_size, row_size))
    
    for i in range(row_size):
        for j in range(col_size):
            new_matrix[j,i] = A[i][j]

    return new_matrix
            
            
