senhaDigitada = input("digite sua senha: ")

senha = "admin@123"
import json

with open("lista_com_aspas.json", mode="r", encoding="utf-8") as arquivos:
    conteudo = json.load(arquivos)
    
def verificar_senha():
    print("verificando se a senha foi vazada...")
        
    if senhaDigitada in conteudo:
            print("melhore sua senha, ela já foi vazada!")
    else:
            print("não essa senha não foi vazada")

if senhaDigitada == senha:
    print("senha correta")
    verificar_senha()
else:
    print("senha incorreta")
    verificar_senha()