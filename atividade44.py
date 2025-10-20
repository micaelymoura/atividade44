# Tabuada Automática
# Peça um número e exiba a tabuada de 1 a 10 usando for.
número= int(input("digite aqui um número: "))
for n in range(1, 11):
    tabuada= número * n
    print(f"o resultado é {número} * {n} = {tabuada}")