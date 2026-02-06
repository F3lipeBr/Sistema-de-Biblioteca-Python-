#aqui estou importante as outras páginas com as classes para o main.py
from biblioteca import Biblioteca
from livro import Livro
from casa import Casa

#função para o menu
def menu():   
    print('\n1 - Ver livros disponíveis')
    print('2 - Emprestar livros')
    print('3 - Ver livros emprestados')
    print('4 - Sair do sistema')

#função para listar todos os livros disponíveis de todas as bibliotecas, e depois retorna a lista para o 
def listar_todos_livros_disponiveis(bibliotecas):
    livros_disponiveis = []

    print('\nLivros disponíveis para empréstimo:')
    contador = 1

    for biblioteca in bibliotecas:
        for livro in biblioteca.livros:
            print(f"{contador} - {livro.nome} - ({biblioteca.nome})")
            livros_disponiveis.append(livro)
            contador += 1
    return livros_disponiveis

#casas criadas
casa1 = Casa('Casa do Felipe')
casa2 = Casa('Casa da Rebeca')

#bibliotecas criadas
biblioteca1 = Biblioteca('Biblioteca Central')
biblioteca2 = Biblioteca('Biblioteca Comunitária')

#lista para listar o nome dos locais depois
bibliotecas = [biblioteca1, biblioteca2]
casas = [casa1, casa2]

# livros da biblioteca 1
biblioteca1.adicionar_livro(Livro('Dom Casmurro'))
biblioteca1.adicionar_livro(Livro('1984'))
biblioteca1.adicionar_livro(Livro('O Pequeno Príncipe'))
biblioteca1.adicionar_livro(Livro('Capitães da Areia'))
biblioteca1.adicionar_livro(Livro('O Hobbit'))

# livros da biblioteca 2
biblioteca2.adicionar_livro(Livro('Harry Potter e a Pedra Filosofal'))
biblioteca2.adicionar_livro(Livro('Senhor dos Anéis: A Sociedade do Anel'))
biblioteca2.adicionar_livro(Livro('A Culpa é das Estrelas'))
biblioteca2.adicionar_livro(Livro('O Alquimista'))
biblioteca2.adicionar_livro(Livro('As Crônicas de Nárnia'))

#loop para o menu
print('\nBem-vindo!')
while True:
    menu()

#força o usuário a escrever um número para navegar no menu
    try:
        escolha = int(input('\nEscolha o que deseja fazer: '))

#se o usuário escrever qualquer coisa que não seja um número, ele retorna o print de erro
    except ValueError:
        print('\nErro! Você precisa digitar um número.')
        continue

#lista os livros disponíveis em cada biblioteca
    if escolha == 1:

        print('\nLivros disponíveis para emprestimo:')
        for biblioteca in bibliotecas:
            biblioteca.ver_livros_disponiveis()

#printa todos os livros disponíveis para empréstimo, e te da a opção de escolher qual livro emprestar
    elif escolha == 2:

        livros = listar_todos_livros_disponiveis(bibliotecas)

#se não existir nenhum livro dentro da lista, ele retorna esse print
        if not livros:
            print('\nNenhum livro disponível.')
            continue

        try:
            opcao = int(input('\nDigite o número de qual livro deseja emprestar: '))

    #como no print ele aparece um numéro a mais no indice, aqui ele coloca 1 a menos na opcao. Isso faz com que o livro seja selecionado corretamente
            livro_escolhido = livros[opcao - 1]
    
    #impede do usuário escolher um livro que não existe
        except (ValueError, IndexError):
            print('\nEscolha inválida! Tente novamente.')
            continue

#deixa escolher para qual casa o livro vai ser emprestado (no futuro quero que o usuário cadastre a casa primeiro, pra só depois conseguir emprestar algum livro)
        print('\nPara qual casa deseja emprestar?')
        for i, casa in enumerate(casas, start=1):
            print(f'{i} - {casa.nome}')

        try:
            escolha_casa = int(input('\nEscolha a casa: '))
            casa_escolhida = casas[escolha_casa - 1]
        except (ValueError, IndexError):
            print('\nCasa inválida.')
            continue

#adiciona o livro à casa que o usuário escolheu 
        livro_escolhido.biblioteca_origem.emprestar_livro(
        livro_escolhido,
        casa_escolhida
        )

    elif escolha == 3:
        
        print('\nLivros emprestados:')
        
        tem_emprestado = False

        for casa in casas:
            if casa.livros:
                tem_emprestado = True
                print(f"\n{casa.nome}:")
                for i, livro in enumerate(casa.livros, start=1):
                    print(f"{i} - {livro.nome}")

        if not tem_emprestado:
            print('\nNenhum livro foi emprestado ainda.')
        #quero que apareça todos os livros emprestados e a casa que eles estão

#evita que o usuário digite um número que não existe no menu
    elif escolha == 4:
        print('\nSaindo do sistema...')
        break

#se for digitado o número 4, encerra o programa
    else:
        print('\nErro! Coloque um número válido.')