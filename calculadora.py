import math
import os

# Função para limpar a tela
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# Função para imprimir em cores
def print_color(texto, cor='default'):
    cores = {
        'default': '\033[0m',
        'verde': '\033[92m',
        'azul': '\033[94m',
        'vermelho': '\033[91m',
        'amarelo': '\033[93m'
    }
    print(f"{cores.get(cor, cores['default'])}{texto}\033[0m")

# Função principal da calculadora
def calculadora():
    historico = []
    
    while True:
        limpar_tela()
        print_color("=== Calculadora Avançada ===", 'azul')
        print_color("Operações disponíveis:", 'verde')
        print("+ Adição (+)")
        print("- Subtração (-)")
        print("* Multiplicação (*)")
        print("/ Divisão (/)")
        print("^ Potência (^)")
        print("sqrt Raiz quadrada (sqrt)")
        print("% Porcentagem (%)")
        print("hist Histórico de operações")
        print("sair Sair da calculadora")

        operacao = input("\nEscolha a operação: ").lower()

        if operacao == 'sair':
            print_color("\nEncerrando calculadora...", 'amarelo')
            break
        
        if operacao == 'hist':
            print_color("\n=== Histórico ===", 'verde')
            if not historico:
                print("Nenhuma operação realizada ainda.")
            else:
                for item in historico:
                    print(item)
            input("\nPressione Enter para voltar ao menu...")
            continue

        if operacao not in ['+', '-', '*', '/', '^', 'sqrt', '%']:
            print_color("Operação inválida! Tente novamente.", 'vermelho')
            input("Pressione Enter para continuar...")
            continue

        try:
            if operacao == 'sqrt':
                num = float(input("Digite o número: "))
                resultado = math.sqrt(num)
                expressao = f"√{num} = {resultado}"
            else:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
                
                if operacao == '+':
                    resultado = num1 + num2
                elif operacao == '-':
                    resultado = num1 - num2
                elif operacao == '*':
                    resultado = num1 * num2
                elif operacao == '/':
                    if num2 == 0:
                        print_color("Erro: Divisão por zero!", 'vermelho')
                        input("Pressione Enter para continuar...")
                        continue
                    resultado = num1 / num2
                elif operacao == '^':
                    resultado = num1 ** num2
                elif operacao == '%':
                    resultado = (num1 * num2) / 100

                expressao = f"{num1} {operacao} {num2} = {resultado}"

            print_color(f"\nResultado: {resultado}", 'amarelo')
            historico.append(expressao)

        except ValueError:
            print_color("Erro: entrada inválida!", 'vermelho')
        
        input("\nPressione Enter para continuar...")

# Rodar a calculadora
calculadora()