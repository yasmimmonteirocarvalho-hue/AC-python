# Exercício 1 – Validação de CPF

cpf = input("Digite o CPF (somente números): ")
cpf = cpf.replace(".", "").replace("-", "").strip()
valido = True

if len(cpf) != 11 or not cpf.isdigit():
    valido = False

if valido and len(set(cpf)) == 1:
    valido = False

if valido:
    soma = 0
    for i in range(9):
        soma += int(cpf[i]) * (10 - i)

    resto = (soma * 10) % 11
    if resto == 10:
        resto = 0
    if resto != int(cpf[9]):
        valido = False

if valido:
    soma = 0
    for i in range(10):
        soma += int(cpf[i]) * (11 - i)

    resto = (soma * 10) % 11
    if resto == 10:
        resto = 0
    if resto != int(cpf[10]):
        valido = False

if valido:
    print(f"CPF {cpf} é VÁLIDO.")
else:
    print(f"CPF {cpf} é INVÁLIDO.")


# Exercício 2 – Apuração de Votos

candidatos = {1: "Eymael", 2: "Levy Fidelix", 3: "Cabo Daciolo"}
votos = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}  # 4=nulo, 5=branco
total = 0

print("Digite os votos (0 para encerrar):")

while True:
    try:
        codigo = int(input("Código do voto: "))
    except ValueError:
        print("Código inválido. Use números de 0 a 5.")
        continue

    if codigo == 0:
        break
    if codigo not in votos:
        print("Código inválido. Tente novamente.")
        continue

    votos[codigo] += 1
    total += 1

if total == 0:
    print("Nenhum voto registrado.")
else:
    print("\n== RESULTADO DA ELEIÇÃO ==")
    for cod, nome in candidatos.items():
        qtd = votos[cod]
        pct = (qtd / total) * 100
        print(f"{nome}: {qtd} votos ({pct:.2f}%)")

    nulos   = votos[4]
    brancos = votos[5]
    print(f"Votos nulos:   {nulos}  ({(nulos  / total) * 100:.2f}%)")
    print(f"Votos brancos: {brancos} ({(brancos / total) * 100:.2f}%)")
    print(f"Total de votos: {total}")


# Exercício 3 – Cálculo de Troco

preco = float(input("Valor da mercadoria: R$ "))
pago  = float(input("Valor pago:          R$ "))

troco_cents = round(pago * 100) - round(preco * 100)

if troco_cents < 0:
    faltam = abs(troco_cents) / 100
    print(f"Faltam R$ {faltam:.2f}!")
elif troco_cents == 0:
    print("Não existe troco!")
else:
    print(f"\nTroco: R$ {troco_cents / 100:.2f}")

    denominacoes = [
        (500, "R$ 5,00"),
        (200, "R$ 2,00"),
        (100, "R$ 1,00"),
        ( 50, "R$ 0,50"),
        ( 25, "R$ 0,25"),
        ( 10, "R$ 0,10"),
        (  5, "R$ 0,05"),
        (  1, "R$ 0,01"),
    ]

    for valor_cents, descricao in denominacoes:
        qtd = troco_cents // valor_cents
        if qtd > 0:
            tipo = "Nota(s)" if valor_cents >= 200 else "Moeda(s)"
            print(f"{qtd} {tipo} de {descricao}")
            troco_cents -= qtd * valor_cents