import math

a = float(input())
b = float(input())
c = float(input())
x = float(input())

delta = b**2 - 4 * a * c

# Cálculo das raízes
raiz1 = (-b + math.sqrt(delta)) / (2 * a)
raiz2 = (-b - math.sqrt(delta)) / (2 * a)

# Cálculo do valor da função para x
resultado = a * x**2 + b * x + c

#duas casas decimais
print(f"raizes: {raiz1:.2f} {raiz2:.2f}")
print(f"resultado para x = {x:.2f}: {resultado:.2f}")
