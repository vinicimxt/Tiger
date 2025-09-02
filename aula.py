# convidados = [{'nome': 'bruno', "idade": 18, "convite": False}, {'nome': 'Fagundes', "idade": 20, "convite": True}, {'nome': 'Alice', "idade": 15, "convite": True}]
# convidados_rejeitados = []

# for pessoa in convidados:
#     if pessoa["idade"] >= 18 and pessoa["convite"]:
#         print("A pessoa com o nome:", pessoa["nome"], "pode entrar no evento!")
#     else:
#         convidados_rejeitados.append(pessoa["nome"])
    
# if convidados_rejeitados:
#     rejeitados_msg = "Lista de rejeitados: "
#     for pessoa_rejeitada in convidados_rejeitados:
#         rejeitados_msg += pessoa_rejeitada.capitalize()
#         if pessoa_rejeitada == convidados_rejeitados[-1]:
#             rejeitados_msg += "."
#         else:
#             rejeitados_msg += ", "

#     print(rejeitados_msg)
from random import choice
import os
import time
import sys
from colorama import init, Fore, Back, Style

elementos = (
    ['🐯'] * 1 +      # mais difícil
    ['🚔'] * 2 +      # segundo mais difícil
    ['🤡'] * 4 +
    ['😍'] * 4 +
    ['💵'] * 4 +
    ['😒'] * 4 +
    ['🍒'] * 4 +
    ['🔔'] * 4 +
    ['⭐'] * 20
)

aposta = 1
user_creditos = 50

init()

def print_menu_inicial():
    menu = """\n\nBem-vindo ao jogo do tigrinho!!
                Escolha a opção desejada:
                    1 - Aumentar aposta
                    2 - Apostar
                    3 - Sacar
                    4 - Depositar
                    5 - Saldo"""
    print(menu)

def aumentar_aposta():
    global aposta
    aposta = int(input("💸💸 Digite a aposta desejada (Cuidado, aposte com responsabilidade): "))

def ganhou():
    global user_creditos, aposta

    ganho = aposta * 2
    print(Fore.GREEN + f"Parabéns seu noia, voce ganhou {ganho} créditos, para de jogar por favor")
    print(Style.RESET_ALL)
    user_creditos += ganho

def jackpot():
    global user_creditos, aposta

    ganho = aposta * 20
    print(Fore.GREEN + f"JACKPOT!!!!!!!!!! SAI DA MINHA CASA DE APOSTA 🐯🐯🐯🚔🚔🚔🐯🚔🚔🚔🚔")
    print(f"VOCE GANHOU (MAS VOU TOMAR DE VOLTA) MISEROS {ganho} CREDITOS!!")
    print(Style.RESET_ALL)
    user_creditos += ganho

def federal_bateu():
    global user_creditos
    print(Fore.RED + f"TOC TOC! QUEM É? POLICIA FEDERAL!!!! 🚔🚔🚔🚔🤡")
    print(f"VOCE FOI PRESO E PERDEU TODOS OS SEUS CREDITOS KKKKKKKKKKKKKKKKKKK BURRO")
    print(Style.RESET_ALL)
    user_creditos = 0

def apostar():
    global user_creditos, aposta
    
    os.system("cls")

    if user_creditos < aposta:
        print(Fore.WHITE + Back.RED + "Diminui essa aposta ou vai depositar dinheiro seu duro falido pobre 🐯🐯🐯💸💸💸🐯")
        print(Style.RESET_ALL)
        return
    
    2
    for _ in range(10):
        jogada_1 = choice(elementos)
        jogada_2 = choice(elementos)
        jogada_3 = choice(elementos)
        sys.stdout.write(f"\r{jogada_1} | {jogada_2} | {jogada_3} ")
        sys.stdout.flush()
        time.sleep(0.15)

    
    jogada_1 = choice(elementos)
    jogada_2 = choice(elementos)
    jogada_3 = choice(elementos)

    print(f"\r{jogada_1} | {jogada_2} | {jogada_3}       ")  # espaços para limpar sobra
    
    if jogada_1 == jogada_2 and jogada_2 == jogada_3:
        if jogada_1 == '🐯':
            jackpot()
        elif jogada_1 == '🚔':
            federal_bateu()
        else:
            ganhou()
    else:
        print(Fore.RED + "Perdeu mais uma noia do caralho, joga mais 🐯🐯🐯🐯🐯")
        print(Style.RESET_ALL)
        user_creditos -= aposta

def sacar():
    global user_creditos
    saque = int(input("Quanto você deseja sacar: "))
    user_creditos -= saque

def depositar():
    global user_creditos
    deposito = int(input("Quanto você deseja depositar: "))
    user_creditos += deposito

while True:
    print_menu_inicial()
    escolha = int(input())

    match (escolha):
        case 1:
            aumentar_aposta()
        case 2:
            apostar()
        case 3:
            sacar()
        case 4:
            depositar()
        case 5:
            print(f"O saldo disponível é: {user_creditos}")
        case _:
            print("Escolha inválida...")