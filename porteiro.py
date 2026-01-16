print("--- Bem-vindo ao evento ---")

idade_texto = input("Qual a sua idade? ") #A resposta sempre sera uma string
idade = int(idade_texto) #Converto a strig para numero

if idade > 65:
    print("Voce tem entrada gratis, aproveite!")
elif idade >= 18:
    print("Sua entrada custa R$20,00. Seja bem-vindo!")
else: 
    print("Acesso permitido apenas para maiores de 18 anos!")