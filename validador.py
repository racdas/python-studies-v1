senha_secreta = "python123"
senha_digitada = ""

while senha_digitada != senha_secreta:
    print("--- Sistema de seguranca ---")
    senha_digitada = input("Por favor, digite a senha: ")

    if senha_digitada == senha_secreta:
        print("Acesso Concedido!")
    else:
        print("Senha incorreta. Tente novamente.")

print("Programa finalizado")