palavra = "Jabuticaba"
letra = "a"

resultado = ""

for caractere in palavra:
    if caractere == letra:
        resultado = resultado + "*"
    else:
        resultado = resultado + caractere
print(resultado)
