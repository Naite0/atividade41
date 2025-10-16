# Validação de Login com While
# Permita que o usuário tente fazer login até digitar a senha correta ("1234"). 
# Mostre uma mensagem de erro a cada tentativa incorreta.

senhacorreta = "1234"
senhadousuario = ""

pergunta = str(input("Digite sua senha: "))

while pergunta != senhacorreta:
    pergunta = str(input("Digite sua senha: "))
    if pergunta == senhacorreta:
        print("Senha correta!")
        break
    else:
        print("Senha incorreta. Tente novamente")