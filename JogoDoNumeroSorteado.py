# JOGO DE ADIVINHAÇÃO

import random

# ------------------------  CONFIGURAÇÕES:




# ------------------------ FUNÇÕES PARA O JOGO
def sortear_Numero(n1, n2): # -> Função para sortear os dois números do palpite!
    return random.randint(n1,n2)

def verificar_Palpite(palpite, numero_Sorteado):

    if palpite < numero_Sorteado:
        return "Maior"

    elif palpite > numero_Sorteado:
        return "Menor"

    elif palpite == numero_Sorteado:
        return "Acertou!"

def menu(): # -> Opção de selecionar algum item do menu do jogo
    escolha = input('O que deseja configurar? 1. Dificuldade\n2. Iniciar Jogo\n3. Sair\nO que deseja realizar?: ')
    return escolha

def escolher_Dificuldade():
        #VALIDAÇÃO DE DIFICULDADE / VIDAS DO JOGO

        try:
          dificuldade = int(input('1. Easy\n2. Medium \n 3.Hard \nSelecione uma dificuldade:'))
        except ValueError:
             print('Dificuldade não encontrada! Tente de novo')
             return 5

        if dificuldade > 3 or dificuldade < 1:
             print('Digite uma dificuldade válida')
             return 5

        elif dificuldade == 1:
            print('Dificuldade Fácil selecionada. Você possui 7 vidas!')
            return 7

        elif dificuldade == 2:
             print('Dificuldade Média selecionada. Você possui 5 vidas!')
             return 5

        else:
             print('Dificuldade difícil selecionada. Você possui 3 vidas')
             return 3

def analisar_Palpite(): #-> Analisa o input do palpite e evita erros de digitação do usuário
     while True:
          try:
               palpite = int(input('Digite seu palpite: '))
               return palpite
          except ValueError:
               print('Número inválido. Tente outro!')

# DEFINIÇÕES:

vidas = 5 # -> Transformei a vida em algo padrão na dificuldade média.
     
# INICIO DO JOGO!
while True:
     escolha = menu()

     if escolha == '1':
          vidas = escolher_Dificuldade()

     elif escolha == '2':
          num1 = int(input('Digite um número: '))
          num2 = int(input('Digite outro número: '))
          print('------------------------JOGO INICIADO!------------------------')

          numero_Sorteado = sortear_Numero(num1, num2)

          # Loop enquanto o jogador ainda tiver vidas
          while vidas > 0:
               print(f"Vidas restantes: {vidas}")
               palpite = analisar_Palpite()
               resultado = verificar_Palpite(palpite, numero_Sorteado)
               
               print(f"Dica: O número secreto é {resultado}")

               if resultado == "Acertou!": # Atenção ao texto exato que sua função retorna
                    print('Parabéns! Você venceu o jogo')
                    break
               
               vidas -= 1
               if vidas == 0:
                    print(f'Fim de jogo! O número era {numero_Sorteado}')
          
     elif escolha == '3':
          print('Obrigado pela atenção. Volte mais tarde!')
          break
