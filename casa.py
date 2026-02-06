class Casa:
    def __init__(self, nome):
        self.nome = nome
        self.livros = []

    def receber_livro(self, livro):
        self.livros.append(livro)

    def devolver_livro(self, livro):
        if livro in self.livros:
            self.livros.remove(livro)
            livro.biblioteca_origem.adicionar_livro(livro)