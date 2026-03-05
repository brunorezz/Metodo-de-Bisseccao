import math

print("=" * 60)
print("MÉTODO DA BISSECÇÃO - GERADOR DE TABELA")
print("=" * 60)
print()
print("Digite a função f(x) usando sintaxe Python.")
print("Exemplos:")
print("   x**2 - 2            (raiz quadrada de 2)")
print("   x**3 - x - 2        (cúbica)")
print("   math.cos(x) - x     (cosseno)")
print("   math.cos(x) - 3     (exponencial)")

# Entrada da função
while True:
    expr = input("f(x) = ").strip()
    try:
        f = lambda x, e=expr: eval(e, {"x": x, "math": math,
                                       "sin": math.sin, "cos": math.cos,
                                       "exp": math.exp, "log": math.log,
                                       "sqrt": math.sqrt, "tan": math.tan})
        f(1.0) # teste
        break
    except Exception as err:
        print(f"   Erro na função: {err}. Tente novamente.\n")

print()

# Entrada do intervalo [a, b]
while True:
    try:
        a = float(input("Valor de a (Ínicio do intervalo): "))
        b = float(input("Valor de b (Fim do intervalo): "))
        if a >= b:
            print(" 'a' deve ser menor que 'b'. Tente novamente. \n" )
            continue
        if f(a) * f(b) > 0:
            print(f" f({a}) = {f(a):.4f} e f({b}) = {f(b):.4f} têm o mesmo sinal.")
            print("     O intervalo deve conter uma raiz (sinais opostos). Tente novamente.\n")
            continue
        break
    except ValueError:
        print("    Digite um número válido.\n")

print()

# Tolerância e máximo de iterações
while True:
    try:
        tol_input = input("Tolerância (padrão 1e - 6): ").strip()
        tol = float(tol_input) if tol_input else 1e-6
        if tol <= 0:
            print("     Tolerância deve ser positiva.\n")
            continue
        break
    except ValueError:
        print("    Digite um número válido (ex: 0.0001 ou 1e-6).\n")

while True:
    try:
        max_input = input("Máximo de iterações (padrão 100): ").strip()
        max_iter = int(max_input) if max_input else 100
        if max_iter <= 0:
            print("     Deve ser um inteiro positivo.\n")
            continue
        break
    except ValueError:
        print("    Digite um número inteiro válido.\n")

# Executar o método e coletar dados
print()
print("=" * 60)
print("                             TABELA DE ITERAÇÕES")
print("=" * 60)
print()

header = f"{'Iter':>4} | {'a':>12} | {'b':>12} | {'c (meio)':>12} | {'f(c)':>14} | {'Erro':>12}"
separator = "-" * len(header)
print(header)
print(separator)

resultado = None
iteracoes = 0

for i in range(1, max_iter + 1):
    c = ( a + b ) / 2
    fc = f(c)
    erro = (b - a) / 2
    iteracoes = i

    print(f"{i:>4} | {a:>12.8f} | {b:>12.8f} | {c:>12.8} | {fc:>14.10f} | {erro:>12.10f}")

    if abs(fc) < tol or erro < tol:
        resultado = c
        break

    if f(a) * fc < 0:
        b = c
    else:
        a = c
else:
    resultado = (a + b) / 2

print(separator)
print()
print("=" * 60)
print("                                RESULTADO")
print("=" * 60)
print(f"   Raiz aproximada    :  {resultado:.10f}")
print(f"   f(raiz)            :  {f(resultado):.2e}")
print(f"   Iterações          :  {iteracoes}")
print(f"   Tolerância usada   :  {tol}")
print("=" * 60)