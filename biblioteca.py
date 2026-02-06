class Biblioteca:
    def __init__(self, nome):
        self.nome = nome
        self.livros = []

    def adicionar_livro(self, livro):
        self.livros.append(livro)
        livro.biblioteca_origem = self
        livro.disponivel = True

    def emprestar_livro(self, livro, casa):
        if livro in self.livros:
            self.livros.remove(livro)
            casa.receber_livro(livro)

            livro.local_atual = casa
            livro.disponivel = False

            print('Sucesso! O livro foi emprestado.')

        else:
            print('Livro não disponível nesta biblioteca.')

    def ver_livros_disponiveis(self):
        print(f'\nLivros disponíveis na {self.nome}:')
        for i, livro in enumerate(self.livros, start=1):
            print(f'{i} - {livro.nome}')