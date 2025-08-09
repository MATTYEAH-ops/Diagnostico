
N = int(input("Ingresa el número de días (N): "))
K = int(input("Ingresa el número mágico (K): "))

suma = N * (N + 1) // 2  


if suma % K == 0:
    print("SI")
else:
    print("NO")
