"""
🎮 Mini Playground de Código - Um Sistema Interativo de Ferramentas
Um programa divertido que reúne 6 funcionalidades Python em um único lugar!
"""

def concatenar_dados():
    """🐾 Concatenando Dados"""
    print("\n" + "="*50)
    print("🐾 CONCATENANDO DADOS")
    print("="*50)
    dado1 = input("Digite o primeiro dado: ")
    dado2 = input("Digite o segundo dado: ")
    resultado = dado1 + dado2
    print(f"✨ Resultado da concatenação: {resultado}")
    return resultado


def repetir_texto():
    """✏️ Repetindo Textos"""
    print("\n" + "="*50)
    print("✏️ REPETINDO TEXTOS")
    print("="*50)
    texto = input("Digite uma string: ")
    try:
        repeticoes = int(input("Quantas vezes repetir? "))
        if repeticoes < 0:
            print("❌ Por favor, digite um número positivo!")
            return
        resultado = texto * repeticoes
        print(f"✨ Resultado: {resultado}")
    except ValueError:
        print("❌ Por favor, digite um número inteiro válido!")


def operacoes_matematicas():
    """📐 Operações Matemáticas Simples"""
    print("\n" + "="*50)
    print("📐 OPERAÇÕES MATEMÁTICAS SIMPLES")
    print("="*50)
    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        
        print("\nEscolha uma operação:")
        print("1️⃣  Adição (+)")
        print("2️⃣  Subtração (-)")
        print("3️⃣  Multiplicação (*)")
        print("4️⃣  Divisão (/)")
        
        operacao = input("Digite o número da operação (1-4): ")
        
        if operacao == "1":
            print(f"✨ {num1} + {num2} = {num1 + num2}")
        elif operacao == "2":
            print(f"✨ {num1} - {num2} = {num1 - num2}")
        elif operacao == "3":
            print(f"✨ {num1} × {num2} = {num1 * num2}")
        elif operacao == "4":
            if num2 != 0:
                print(f"✨ {num1} ÷ {num2} = {num1 / num2}")
            else:
                print("❌ Erro: Não é possível dividir por zero!")
        else:
            print("❌ Operação inválida!")
    except ValueError:
        print("❌ Por favor, digite números válidos!")


def verificar_par_impar():
    """🧮 Verificando Números Pares e Ímpares"""
    print("\n" + "="*50)
    print("🧮 VERIFICANDO PARES E ÍMPARES")
    print("="*50)
    try:
        numero = int(input("Digite um número inteiro: "))
        if numero % 2 == 0:
            print(f"✨ {numero} é um número PAR! 🎯")
        else:
            print(f"✨ {numero} é um número ÍMPAR! 🎯")
    except ValueError:
        print("❌ Por favor, digite um número inteiro válido!")


def calcular_media():
    """📚 Calculando Média de Notas"""
    print("\n" + "="*50)
    print("📚 CALCULANDO MÉDIA DE NOTAS")
    print("="*50)
    try:
        nota1 = float(input("Digite a primeira nota: "))
        nota2 = float(input("Digite a segunda nota: "))
        nota3 = float(input("Digite a terceira nota: "))
        
        # Validar intervalo de notas
        if not (0 <= nota1 <= 10 and 0 <= nota2 <= 10 and 0 <= nota3 <= 10):
            print("❌ As notas devem estar entre 0 e 10!")
            return
        
        media = (nota1 + nota2 + nota3) / 3
        print(f"\n✨ Notas: {nota1}, {nota2}, {nota3}")
        print(f"✨ Média: {media:.2f}")
        
        if media >= 7:
            print("🎉 Parabéns! Aprovado!")
        elif media >= 5:
            print("⚠️ Atenção! Recuperação!")
        else:
            print("❌ Reprovado!")
    except ValueError:
        print("❌ Por favor, digite números válidos!")


def verificar_palindromo():
    """🔄 Verificando Palíndromos"""
    print("\n" + "="*50)
    print("🔄 VERIFICANDO PALÍNDROMOS")
    print("="*50)
    texto = input("Digite uma palavra: ").lower().replace(" ", "")
    
    if len(texto) == 0:
        print("❌ Por favor, digite uma palavra válida!")
        return
    
    texto_invertido = texto[::-1]
    
    print(f"Palavra original: {texto}")
    print(f"Palavra invertida: {texto_invertido}")
    
    if texto == texto_invertido:
        print(f"✨ '{texto}' É UM PALÍNDROMO! 🎯")
    else:
        print(f"✨ '{texto}' NÃO é um palíndromo!")


def menu_principal():
    """Exibe o menu principal e gerencia a navegação"""
    while True:
        print("\n" + "🎮 "*10)
        print("\n🎮 BEM-VINDO AO MINI PLAYGROUND DE CÓDIGO! 🎮\n")
        print("Escolha uma funcionalidade:")
        print("1️⃣  🐾 Concatenar Dados")
        print("2️⃣  ✏️ Repetir Texto")
        print("3️⃣  📐 Operações Matemáticas")
        print("4️⃣  🧮 Verificar Par/Ímpar")
        print("5️⃣  📚 Calcular Média de Notas")
        print("6️⃣  🔄 Verificar Palíndromo")
        print("0️⃣  ❌ Sair\n")
        
        escolha = input("Digite o número da opção desejada: ")
        
        if escolha == "1":
            concatenar_dados()
        elif escolha == "2":
            repetir_texto()
        elif escolha == "3":
            operacoes_matematicas()
        elif escolha == "4":
            verificar_par_impar()
        elif escolha == "5":
            calcular_media()
        elif escolha == "6":
            verificar_palindromo()
        elif escolha == "0":
            print("\n👋 Obrigado por usar o Mini Playground! Até logo! 👋\n")
            break
        else:
            print("\n❌ Opção inválida! Tente novamente.")
        
        input("\n⏎ Pressione ENTER para continuar...")


if __name__ == "__main__":
    menu_principal()
