cliente = input("Digite seu Nome: ")
documento = input("Digite seu CPF: ")
anos = int(input("Digite sua idade: "))
categoria = input("Digite o seu plano (Bronze, Prata, Ouro) ").upper()

print("\nBEM-VINDO À LOCADORA")
print("Cliente: " + cliente)
print("CPF: " + documento)
print("Idade: " + str(anos))
print("Plano: " + categoria)

print("\nFILMES DISPONÍVEIS:\n")

catalogo_basico = [
    "Forrest Gump",
    "Toy Story",
    "O Rei Leão",
    "Jurassic Park",
    "Titanic",
    "Harry Potter e a Pedra Filosofal",
    "De Volta para o Futuro",
]

catalogo_plus = [
    "Matrix",
    "Gladiador",
    "Os Vingadores",
]

catalogo_premium = [
    "Interestelar",
    "Clube da Luta",
    "A Origem",
]

catalogo_terror = [
    "O Exorcista",
    "It — A Coisa",
]

if categoria == "BRONZE":

    print("\nFilmes disponíveis:")

    for titulo in catalogo_basico:
        print("-", titulo)

elif categoria == "PRATA" or categoria == "OURO":

    print("\nFilmes disponíveis:")

    for titulo in catalogo_basico:
        print("-", titulo)

    for titulo in catalogo_plus:
        print("-", titulo)

    if categoria == "OURO":

        for titulo in catalogo_premium:
            print("-", titulo)

    if anos >= 18:

        print("\nFilmes de terror:")

        for titulo in catalogo_terror:
            print("-", titulo)

else:
    print("Erro: plano inválido!")