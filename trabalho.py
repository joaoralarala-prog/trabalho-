# --- 1. Definindo o "Molde" para um Funcionário ---
class Funcionario:
    """Representa um funcionário com suas informações essenciais."""
    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        # Convertemos o salário para float para garantir que o cálculo da média funcione
        try:
            self.salario = float(salario)
        except ValueError:
            print(f"⚠️ Atenção: Salário inválido para {nome}. Definido como 0.0.")
            self.salario = 0.0

    def __str__(self):
        """Retorna uma representação amigável do objeto (para listagem)."""
        return f"🧑 Nome: {self.nome} | 💼 Cargo: {self.cargo} | 💰 Salário: R$ {self.salario:,.2f}"

# --- 2. Definindo o "Gerenciador" da Lista de Funcionários ---
class GerenciadorRH:
    """Gerencia todas as operações de RH sobre a lista de funcionários."""
    
    # Criar uma lista de funcionários (inicialização)
    def __init__(self):
        self.lista_funcionarios = []
        print("✅ Gerenciador de RH iniciado. Pronto para cuidar da nossa equipe!")

    # Adicionar funcionários a esta lista (humanizado: "dar as boas-vindas")
    def adicionar_funcionario(self, funcionario):
        """Dá as boas-vindas a um novo membro da equipe."""
        self.lista_funcionarios.append(funcionario)
        print(f"\n✨ Bem-vindo(a), {funcionario.nome}! O time fica mais forte com você.")

    # Listar funcionários (humanizado: "mostrar a equipe")
    def listar_funcionarios(self):
        """Mostra todos os membros da nossa equipe."""
        if not self.lista_funcionarios:
            print("\n😔 A equipe está vazia. Precisamos contratar!")
            return

        print("\n--- 👥 LISTA COMPLETA DA EQUIPE ---")
        for i, func in enumerate(self.lista_funcionarios, 1):
            # Usando o método __str__ definido na classe Funcionario
            print(f"[{i}] {func}")
        print("-----------------------------------")

    # Buscar funcionário por nome (humanizado: "encontrar alguém rapidamente")
    def buscar_funcionario_por_nome(self, nome_busca):
        """Tenta encontrar um funcionário pelo nome (busca parcial/insensível a maiúsculas/minúsculas)."""
        nome_busca_lower = nome_busca.lower()
        encontrados = [
            func for func in self.lista_funcionarios 
            if nome_busca_lower in func.nome.lower()
        ]

        if encontrados:
            print(f"\n🔍 {len(encontrados)} Funcionário(s) encontrado(s) para '{nome_busca}':")
            for func in encontrados:
                print(f"- {func}")
        else:
            print(f"\n❌ Ninguém encontrado com o nome '{nome_busca}'.")
        
        return encontrados

    # Calcular média salarial (humanizado: "análise financeira da equipe")
    def calcular_media_salarial(self):
        """Calcula a média salarial de toda a equipe."""
        if not self.lista_funcionarios:
            return 0.0

        total_salarios = sum(func.salario for func in self.lista_funcionarios)
        quantidade = len(self.lista_funcionarios)
        media = total_salarios / quantidade
        
        print(f"\n📊 ANÁLISE SALARIAL DA EQUIPE:")
        print(f"  Total de membros: {quantidade}")
        print(f"  Soma total dos salários: R$ {total_salarios:,.2f}")
        print(f"  MÉDIA SALARIAL: R$ {media:,.2f}")
        
        return media

# --- 3. EXECUTANDO O SISTEMA (Exemplo de uso) ---
if __name__ == "__main__":
    
    # 1. Cria a instância do Gerenciador de RH
    rh = GerenciadorRH()
    
    # 2. Adicionar funcionários
    print("\n--- PASSO 1: CONTRATAÇÃO ---")
    rh.adicionar_funcionario(Funcionario("Alice Silva", "Desenvolvedora Pleno", 4500.00))
    rh.adicionar_funcionario(Funcionario("Bruno Mendes", "Gerente de Projetos", 8200.50))
    rh.adicionar_funcionario(Funcionario("Carlos Alberto", "Estagiário de Marketing", 1500.00))
    rh.adicionar_funcionario(Funcionario("Daniela Silva", "Analista Financeira", 5800.00))
    
    # 3. Listar funcionários
    print("\n--- PASSO 2: VISUALIZAR A EQUIPE ---")
    rh.listar_funcionarios()
    
    # 4. Buscar funcionário por nome
    print("\n--- PASSO 3: BUSCANDO ALGUÉM ---")
    rh.buscar_funcionario_por_nome("silva") # Busca por parte do nome
    rh.buscar_funcionario_por_nome("Carlos")
    rh.buscar_funcionario_por_nome("Zé Ninguém")
    
    # 5. Calcular média salarial
    print("\n--- PASSO 4: CALCULAR MÉDIA ---")
    rh.calcular_media_salarial()