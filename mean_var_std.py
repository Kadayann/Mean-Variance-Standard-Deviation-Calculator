import numpy as np

def calculate(data):
    if len(data) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(data).reshape(3, 3)

    col_means, row_means = [], []
    col_vars, row_vars = [], []
    col_stds, row_stds = [], []
    col_max, row_max = [], []
    col_min, row_min = [], []
    col_sum, row_sum = [], []

    for i in range(3):
        col_means.append(np.mean(matrix[:, i]).tolist())
        row_means.append(np.mean(matrix[i, :]).tolist())

        col_vars.append(np.var(matrix[:, i]).tolist())
        row_vars.append(np.var(matrix[i, :]).tolist())

        col_stds.append(np.std(matrix[:, i]).tolist())
        row_stds.append(np.std(matrix[i, :]).tolist())

        col_max.append(np.max(matrix[:, i]).tolist())
        row_max.append(np.max(matrix[i, :]).tolist())

        col_min.append(np.min(matrix[:, i]).tolist())
        row_min.append(np.min(matrix[i, :]).tolist())

        col_sum.append(np.sum(matrix[:, i]).tolist())
        row_sum.append(np.sum(matrix[i, :]).tolist())

    calculations = {
        'mean': [col_means, row_means, np.mean(matrix).tolist()],
        'variance': [col_vars, row_vars, np.var(matrix).tolist()],
        'standard deviation': [col_stds, row_stds, np.std(matrix).tolist()],
        'max': [col_max, row_max, np.max(matrix).tolist()],
        'min': [col_min, row_min, np.min(matrix).tolist()],
        'sum': [col_sum, row_sum, np.sum(matrix).tolist()]
    }

    return calculations
