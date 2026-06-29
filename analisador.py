senha = input("Digite a senha: ")

quantidade = len(senha)
if quantidade > 11:
    print("Excelente! Sua senha possui um ótimo tamanho.")
elif quantidade > 7:
    print("Bom! Sua senha atende ao tamanho mínimo recomendado.")
else:
    print("Senha muito curta.")
print("Sua senha possui", quantidade, "caracteres.")

temMaiusc = False
temmminus = False
temnum = False
temcaracteres = False

for letra in senha:
    if letra.isupper():
        temMaiusc = True
    elif letra.islower():
        temmminus = True
    elif letra.isdigit():
        temnum = True 
    else: 
        temcaracteres = True


print()
