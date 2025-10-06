# funcionario.py

class Funcionario:
    """
    Representa um funcionário com nome e salário.
    """
    def __init__(self, nome, salario):
        """
        Inicializa o funcionário com nome e salário.
        """
        self.nome = nome
        self.salario = salario

    def verificar_faixa(self):
        """
        Verifica se o salário está acima ou abaixo da média (R$ 3000).

        Retorna:
            str: "Acima da média" ou "Abaixo da média".
        """
        if self.salario >= 3000:
            return "Acima da média"
        else:
            return "Abaixo da média"

# --- Programa Principal ---
if __name__ == '__main__':
    # 1. Cria os objetos Funcionário
    funcionarios = [
        Funcionario("Alice", 3500.00),
        Funcionario("Bruno", 2200.00),
        Funcionario("Carla", 4800.00),
        Funcionario("David", 1950.00),
        Funcionario("Elena", 3000.00) # Salário no limite, deve ser "Acima da média"
    ]

    # Contadores para o Desafio Extra
    acima_da_media = 0
    abaixo_da_media = 0

    print("--- Relatório de Funcionários ---")

    # 2. Usa um for para mostrar os dados e verificar a faixa salarial
    for func in funcionarios:
        situacao = func.verificar_faixa()

        print(f"\nNome: {func.nome}")
        print(f"Salário: R$ {func.salario:.2f}")
        print(f"Situação: {situacao}")

        # Atualiza os contadores
        if situacao == "Acima da média":
            acima_da_media += 1
        else:
            abaixo_da_media += 1

    print("\n--- Desafio Extra: Resumo ---")
    print(f"Funcionários Acima da Média (>= R$ 3000): {acima_da_media}")
    print(f"Funcionários Abaixo da Média (< R$ 3000): {abaixo_da_media}")
    print("-----------------------------")