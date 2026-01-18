class Contato:  # Esta classe servira para organizar os dados
    #Este é o construtor da classe contato
    def __init__(self, nome, telefone, email, twitter, instagram):
        self.nome = nome
        self.telefone = telefone
        self.email = email
        self.twitter = twitter
        self.instagram = instagram


class Agenda:  # Esta classe encapsula o dicionario contatos e os metodos para
    # manipular a agenda
    # Função construtora da classe Agenda
    def __init__(self):
        self.contatos = {}

    # Função que insere os dados dos contatos e guarda no dicionario
    def adicionar(self):  #
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        email = input("E-mail: ")
        twitter = input("Twitter: ")
        instagram = input("Instagram: ")

        self.contatos[nome] = Contato(nome, telefone, email, twitter, instagram)

    # Função que procura por um nome no dicionario de contatos e retorna suas
    # informações, ou seja, faz uma consulta
    def consultar(self, nome):
        if nome in self.contatos:
            contato = self.contatos[nome]
            return vars(contato)
        return "Contato não encontrado"

    # Função pela qual podemos remover os contatos, para isto ela procura por
    # um nome no dicionario
    def eliminar(self, nome):
        if nome in self.contatos:
            del self.contatos[nome]
            return "Contato removido"
        return "Contato não encontrado"

    # Função que altera os dados previamente cadastrados, para isto
    # procura por um nome
    def alterar(self, nome):
        if nome in self.contatos:
            contato = self.contatos[nome]
            contato.nome = input("Novo Nome: ")
            contato.telefone = input("Novo Telefone: ")
            contato.email = input("Novo E-mail: ")
            contato.twitter = input("Novo Twitter: ")
            contato.instagram = input("Novo Instagram: ")
            return "Contato alterado com sucesso"
        return "Contato não encontrado"

    # Função que permite a inclusão de mais de 2 usuarios
    # Nela, informaremos a quantidade de usuarios que queremos adicionar
    # Repetira a função para adicionar até que a quantidade seja atingida
    def multiple(self, n):
        for _ in range(n):
            self.adicionar()
        return f"{n} Contatos Adicionados"

    # Função que gera um relatorio contendo os dados de todos os contatos cadastrados
    # Vale ressaltar que ela faz esse relatorio em formato de tabela, como foi pedido
    # E enumera os contatos por ordem de inclusão, ou seja o numero 1 é o primeiro contato inserido
    def gerar_relatorio(self):
        print(f"{'Número':<10}{'Nome':<20}{'Telefone':<15}{'E-mail':<30}{'Twitter':<20}{'Instagram':<20}")
        for i, (nome, contato) in enumerate(self.contatos.items(), start=1):
            print(
                f"{i:<10}{contato.nome:<20}{contato.telefone:<15}{contato.email:<30}{contato.twitter:<20}{contato.instagram:<20}")

    # função que ira mostrar os dados de todos os contatos
    # Esta separa os dados por virgula na ordem pedida na atividade
    def separar_por_virgula(self):
        for contato in self.contatos.values():
            print(f"• {contato.nome}, {contato.telefone}, {contato.email}, {contato.twitter}, {contato.instagram}")

    # Função na qual o menu foi transformado
    # A partir dela sera chamado o menu
    # Vai executar a opção escolhida e retornar as demais funções
    # A opção 8 seria só para dar um break, sair, do programa
    def menu(self):
        print("~" * 15)
        print("Menu da Agenda")
        print("~" * 15)

        while True:
            print("1. Inserir Contato")
            print("2. Consulta Contato")
            print("3. Remove Contato")
            print("4. Altera Contato")
            print("5. Inserir Varios Contatos")
            print("6. Gerar Relatório")
            print("7. Mostrar contatos com atributos separados por virgula")
            print("8. Sair")
            escolha = input("Escolha uma opção: ")

            if escolha == "1":
                self.adicionar()
            elif escolha == "2":
                nome = input("Nome do contato a ser consultado: ")
                print(self.consultar(nome))
            elif escolha == "3":
                nome = input("Nome do contato a ser removido: ")
                print(self.eliminar(nome))
            elif escolha == "4":
                nome = input("Nome do contato a ser alterado: ")
                print(self.alterar(nome))
            elif escolha == "5":
                n = int(input("Número de contatos a serem adicionados: "))
                print(self.multiple(n))
            elif escolha == "6":
                self.gerar_relatorio()
            elif escolha == "7":
                self.separar_por_virgula()
            elif escolha == "8":
                break
            else:
                print("Opção inválida. Por favor, tente novamente.")


# Estas ultimas duas linhas chamam um objeto da classe Agenda
# e chamam seu metodo menu
# Isto permite iniciar o programa e que possamos interatuar com ele atraves do menu
agenda = Agenda()
agenda.menu()
