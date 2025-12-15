def generar_espiral(N):
    if N < 3:
        print("N debe ser >= 3")
        return None

    matriz = [[0] * N for _ in range(N)]
    direcciones = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    dir_index = 0
    x, y = 0, 0

    for num in range(1, N*N + 1):
        matriz[x][y] = num
        nx, ny = x + direcciones[dir_index][0], y + direcciones[dir_index][1]
        if not (0 <= nx < N and 0 <= ny < N and matriz[nx][ny] == 0):
            dir_index = (dir_index + 1) % 4
            nx, ny = x + direcciones[dir_index][0], y + direcciones[dir_index][1]
        x, y = nx, ny

    return matriz

def main():
    try:
        N = int(input("Ingrese N (>=3): "))
        if N < 3:
            print("N debe ser >=3")
            return
        espiral = generar_espiral(N)
        if espiral:
            for fila in espiral:
                print(" ".join(f"{num:3}" for num in fila))
    except ValueError:
        print("Debe ingresar un número entero.")

if __name__ == "__main__":
    main()
        