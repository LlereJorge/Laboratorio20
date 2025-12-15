import math

def normalizar(lista, modo):
    if modo not in ["minmax", "zscore", "unit"]:
        raise ValueError("Modo no válido. Usar 'minmax', 'zscore' o 'unit'.")

    if not lista:
        return []

    if modo == "minmax":
        min_val = min(lista)
        max_val = max(lista)
        if max_val == min_val:
            return [0.0] * len(lista)
        return [(x - min_val) / (max_val - min_val) for x in lista]

    elif modo == "zscore":
        n = len(lista)
        media = sum(lista) / n
        varianza = sum((x - media) ** 2 for x in lista) / n
        desviacion = math.sqrt(varianza)
        if desviacion == 0:
            return [0.0] * len(lista)
        return [(x - media) / desviacion for x in lista]

    elif modo == "unit":
        norma = math.sqrt(sum(x ** 2 for x in lista))
        if norma == 0:
            return [0.0] * len(lista)
        return [x / norma for x in lista]

valores = [10, 20, 30]
print("Original:", valores)
print("minmax:", normalizar(valores, "minmax"))
print("zscore:", normalizar(valores, "zscore"))
print("unit:", normalizar(valores, "unit"))

