import numpy as np

def normalizar_np(lista, modo):
    arr = np.array(lista, dtype=float)
    if modo == "minmax":
        min_val, max_val = arr.min(), arr.max()
        if max_val == min_val:
            return np.zeros_like(arr)
        return (arr - min_val) / (max_val - min_val)
    elif modo == "zscore":
        mean, std = arr.mean(), arr.std()
        if std == 0:
            return np.zeros_like(arr)
        return (arr - mean) / std
    elif modo == "unit":
        norm = np.linalg.norm(arr)
        if norm == 0:
            return np.zeros_like(arr)
        return arr / norm
    else:
        raise ValueError("Modo no válido.")

valores = [10, 20, 30]
print("Original:", valores)
print("minmax:", normalizar_np(valores, "minmax"))
print("zscore:", normalizar_np(valores, "zscore"))
print("unit:", normalizar_np(valores, "unit"))
