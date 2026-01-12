class Heroi:
    def __init__(self, nome, idade, tipo):
        self.nome = nome
        self.idade = idade
        self.tipo = tipo

    def atacar(self):
        ataque = ""
        # Tratamento para garantir que funcione com maiúsculas ou minúsculas
        tipo_lower = self.tipo.lower()

        if tipo_lower == "mago":
            ataque = "magia"
        elif tipo_lower == "guerreiro":
            ataque = "espada"
        elif tipo_lower == "monge":
            ataque = "artes marciais"
        elif tipo_lower == "ninja":
            ataque = "shuriken"
        else:
            ataque = "um ataque desconhecido"

        print(f"O {self.tipo} atacou usando {ataque}")

# --- Programa Principal (Interativo) ---

print("Bem-vindo ao Gerador de Aventuras!")

# Laço 'while True' para repetir o programa até o usuário decidir parar
while True:
    print("\n--- Crie seu novo Herói ---")
    
    # Coletando dados do usuário
    nome_input = input("Digite o nome do herói: ")
    idade_input = input("Digite a idade do herói: ")
    
    # Exibe as opções válidas para ajudar o usuário
    print("Tipos disponíveis: [guerreiro, mago, monge, ninja]")
    tipo_input = input("Digite o tipo do herói: ")

    # Instanciando o objeto com os dados digitados
    meu_heroi = Heroi(nome_input, idade_input, tipo_input)

    # Executando a ação
    print("-" * 30) # Separador visual
    meu_heroi.atacar()
    print("-" * 30)

    # Verifica se o usuário quer continuar
    continuar = input("Deseja criar outro herói? (S/N): ").upper()
    
    if continuar == "N":
        print("Encerrando a aventura...")
        break # Quebra o laço while e encerra o programa