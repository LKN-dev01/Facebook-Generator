#ESTA DEVAGAR O CADASTRO POIS MEU PC É BEMMM FRACO ENTÃO TEM QUE SER TUDO LENTAMENTE
#MODIFICAR OS time.sleep(velocidade) PRA UM CADASTRO MAIS RÁPIDO

#TEM O SCRIPT CHAMADO: "auxiliar.py" LÁ VOCE SELECIONA NOS "pyautogui.click(cordenadas)" E COLOCA AS CORDENADAS DO SEU PC
#RODAR O CÓDIGO AUXILIAR.PY E COLOCAR SOBRE O BOTÃO DITO

#USAR COM O NAVEGADOR ABERTO E O BLOCO DE NOTAS MINIMIZADO APÓS EXECUTAR

import pyautogui
import time
import os
import random #importes

#datas usadas pra criação das contas
nomes_masc = ["Matthias","Aquilino", "Malaquias", "Alford", "Oalo", "Mark", "Anne", "Abad", "Nemesio", "Lorenzo"]
nomes_fem = ["Leticia", "Luna", "Emilliana", "Luana", "Porsana", "Afrodite", "Nuna"]
sobres = ["Leno", "Lima", "Narvale", "Bonso", "Neves", "Afonso"]

def geradorSenha(): #Gerar uma senha
    return random.choice(nomes_masc) + "_" + str(random.randint(19, 1999))

def guardarUsuario(senha):
    pyautogui.PAUSE = 1
    try:
        os.system('powershell -command "(New-Object -ComObject WScript.Shell).AppActivate(\'Bloco de Notas\')"')
    except ValueError:
        print("ERROR\nNão aberto!")
    pyautogui.write(f"{pyautogui.hotkey("ctrl", "v")}\nSenha: {senha}\n\n")
    try:
        os.system('powershell -command "(New-Object -ComObject WScript.Shell).AppActivate(\'Google Chrome\')"')
    except ValueError:
        print("ERROR\nNão aberto!")
    pyautogui.PAUSE = 0.3

def entrarnoSite_email():
    pyautogui.hotkey("ctrl", "l")
    pyautogui.write("temp-mail.org")
    pyautogui.press("enter")

def randomizarEmail():
    pyautogui.click(x=904, y=539)#deleta o email antigo (no site do email)
    time.sleep(15)#espera o site carregar com o email
    pyautogui.click(x=881, y=275)#copia o email novo

def entrarFacebook_cad():
    pyautogui.write("pt-br.facebook.com")
    pyautogui.press("enter")
    time.sleep(8) #entra no facebook

    for i in range(0, 4):
        pyautogui.press("tab") #acessa o cadastro
    pyautogui.press("enter")
    time.sleep(4)

def facebookCadastrando(senha):
    pyautogui.PAUSE = 0.2 #pra fazer mais rápido o cadastro
    pyautogui.press("tab")
    pyautogui.write(nome)

    pyautogui.press("tab")
    pyautogui.write(sobrenome)

    pyautogui.press("tab")
    pyautogui.press("tab")

    for i in range(0, vezes_dia):#dia
        pyautogui.press("down")
    pyautogui.press("enter")
    pyautogui.press("tab")

    pyautogui.press("tab")
    for i in range(0, vezes_mes):#mes
        pyautogui.press("down")
    pyautogui.press("enter")
    pyautogui.press("tab")

    pyautogui.press("tab")
    for i in range(0, vezes_ano):#ano
        pyautogui.press("down")
    pyautogui.press("enter")
    pyautogui.press("tab")
    
    time.sleep(3)#Selecionando o genero (por padrão é usado apenas o pronome neutro)
    pyautogui.scroll(-100)
    time.sleep(2)
    pyautogui.click(x=861, y=375)#clicando sobre o genero "Personalizado" (do facebook no cadastro)
    pyautogui.press("tab")
    pyautogui.press("enter")

    for i in range(0,3):
        pyautogui.press("down")
    pyautogui.press("enter")
    pyautogui.press("tab")#finalizado o genero

    pyautogui.press("tab")
    pyautogui.hotkey("ctrl", "v")#Colamento do email

    pyautogui.press("tab")
    pyautogui.write(senha)#definição da senha
    pyautogui.PAUSE = 0.3

def finalFacebook_cad():
    for i in range(0, 5):
        pyautogui.press("tab")#indo pro botão pra finalizar
    pyautogui.press("enter")
    time.sleep(1.5)
    pyautogui.press("enter")

    time.sleep(15)#espera o site carregar

def pegarCodigo():
    pyautogui.hotkey("ctrl", "pageup")#indo pro site do email
    time.sleep(2)
    pyautogui.scroll(-400)#scrollando até o email
    time.sleep(2)
    pyautogui.click(x=658, y=488)#clicando no email (no site do email)
    time.sleep(8)
    pyautogui.scroll(-600)#scrollando até o código
    time.sleep(4)
    pyautogui.doubleClick(x=445, y=405)#selecionando o código

def saindodaConta():
    time.sleep(5)

    for i in range(0, 6):#selecionando o menu
        pyautogui.press("tab")
    pyautogui.press("enter")

    for i in range(0, 3):#selecionando o "sair"
        pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.press("tab")
    pyautogui.press("enter")#saiu

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5
preferir_vezes = int(input("Quantas contas?\n:")) #Quantidade de contas

for i in range(0, preferir_vezes):
    vezes_dia = random.randint(0, 10) #definição da datas de nascimento
    vezes_mes = random.randint(0, 12)
    vezes_ano = random.randint(18, 30)
    esc_genero = random.randint(1, 2)

    if esc_genero == 1: #sisteminha pra criação de conta fem ou masc
        nome = random.choice(nomes_masc)
    else:
        nome = random.choice(nomes_fem)
    sobrenome = random.choice(sobres)

    senha = geradorSenha()

    time.sleep(5) #inicio do programa em 5 secs pra dar tempo de abrir o navegador (NAO MODIFICAR)

    entrarnoSite_email()
    time.sleep(2)
    randomizarEmail()
    pyautogui.hotkey("ctrl", "t")#cria outra aba

    #INDO FACEBOOK
    time.sleep(3)
    
    #CADASTRANDO
    entrarFacebook_cad()
    facebookCadastrando(senha)
    finalFacebook_cad()
    guardarUsuario(senha)# guarda o usuario

    #PEGANDO CÓDIGO
    pegarCodigo()
    time.sleep(3)
    pyautogui.hotkey("ctrl", "c")#copiando o código
    pyautogui.hotkey("ctrl", "pageup")#voltando pro facebook

    time.sleep(4)
    pyautogui.hotkey("ctrl", "v")#colando o código

    #TERMINANDO DE CRIAR A CONTA
    for i in range(0, 3):
        pyautogui.press("tab")#indo pro botão de continuar
    pyautogui.press("enter")

    time.sleep(4)
    pyautogui.press("enter")
    time.sleep(8)#esperando carregar

    saindodaConta()
    
    time.sleep(3)
    pyautogui.hotkey("ctrl", "w") #pra fechar a aba