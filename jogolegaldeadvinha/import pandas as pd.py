import pandas as pd # type: ignore

print("=== JOGO DE ADIVINHAÇÃO ===")
print("Escolha a dificuldade:")
print("1 - Fácil (1 a 10 - 5 tentativas)")
print("2 - Médio (1 a 50 - 7 tentativas)")
print("3 - Difícil (1 a 100 - 10 tentativas)")


while True:
    escolha = input("\nDigite o número da dificuldade (1, 2 ou 3): ")
    
    if escolha == '1':
        limite_numero = 10
        total_tentativas = 5
        break
    elif escolha == '2':
        limite_numero = 50
        total_tentativas = 7
        break
    elif escolha == '3':
        limite_numero = 100
        total_tentativas = 10
        break
    else:
        print("Opção inválida! Por favor, escolha 1, 2 ou 3.")

numero_secreto = random.randint(1, limite_numero)
print(f"\nJogo iniciado! Tente adivinhar o número entre 1 e {limite_numero}.")


for tentativa_atual in range(1, total_tentativas + 1):
    
    while True:
        palpite_str = input(f"\nTentativa {tentativa_atual} de {total_tentativas}. Digite seu número: ")

        if not palpite_str.isdigit: