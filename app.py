import os

restaurantes = [{"nome": "Sushi","categoria": "Japonesa" , "ativo": False}, {"nome": "Pizza Supreme", "categoria": "Italiana", "ativo": True}, {"nome": "Burger King", "categoria": "Americana", "ativo": False}]

def exibir_nome_programa():
    """Função para exibir o nome do programa."""
    print("""        
    ▒█▀▀▀ █▀▀█ █▀▀█ █▀▀▄ ▒█▀▀▀ ░▀░ █▀▀▄ █▀▀▄ █▀▀ █▀▀█ 
    ▒█▀▀▀ █░░█ █░░█ █░░█ ▒█▀▀▀ ▀█▀ █░░█ █░░█ █▀▀ █▄▄▀ 
    ▒█░░░ ▀▀▀▀ ▀▀▀▀ ▀▀▀░ ▒█░░░ ▀▀▀ ▀░░▀ ▀▀▀░ ▀▀▀ ▀░▀▀
    """)

def exibir_menu():
    """Função para exibir o menu principal do aplicativo."""
    print("1. Cadastrar restaurante")
    print("2. Listar restaurantes")
    print("3. Ativar/Desativar restaurante")
    print("4. Sair\n")

def finalizar_app():
    """Função para finalizar o aplicativo."""
    exibir_subtitulo("Finalizando o aplicativo...")

def voltar_ao_menu_principal():
    """Função para voltar ao menu principal após uma ação."""
    input("\nDigite qualquer tecla para voltar ao menu principal... ")
    main()    

def opcao_invalida():
    """Função para exibir uma mensagem de opção inválida e voltar ao menu principal.

    Outputs:
    - Exibe uma mensagem de erro e chama a função voltar_ao_menu_principal
    """
    print("Opção inválida. Por favor, tente novamente.\n")
    voltar_ao_menu_principal()

def exibir_subtitulo(txt):
    """Função para exibir um subtítulo formatado.
    Inputs:
    - txt: Texto do subtítulo a ser exibido

    Outputs:
    - Exibe o subtítulo formatado com linhas acima e abaixo
    """
    os.system("cls")
    linha = "*" * (len(txt))
    print(linha)
    print(txt)
    print(linha)
    print()


def cadastrar_restaurante():
    """Função para cadastrar um novo restaurante.
    
    Inputs:
    - Nome do restaurante
    - Categoria do restaurante

    Outputs:
    - Mensagem de sucesso ao cadastrar o restaurante
    """
    exibir_subtitulo("Cadastro de Restaurante")
    nome_restaurante = input("Digite o nome do restaurante que deseja cadastrar: ")
    categoria = input(f"Digite a categoria do restaurante {nome_restaurante}: ")
    dados_restaurante = {"nome": nome_restaurante, "categoria": categoria, "ativo": False}
    restaurantes.append(dados_restaurante)
    print(f"Restaurante '{nome_restaurante}' cadastrado com sucesso!")
    voltar_ao_menu_principal()
    
def listar_restaurantes():
    """Função para listar todos os restaurantes cadastrados.

    Outputs:
    - Exibe uma tabela com o nome, categoria e status (ativo/desativado)
    """
    exibir_subtitulo("Lista de Restaurantes")

    print(f"Nome do Restaurante".ljust(23) + "| Categoria".ljust(23) + "| Status")
    for restaurante in restaurantes:
        nome_restaurante = restaurante["nome"]
        categoria = restaurante["categoria"]
        ativo = "Ativado" if restaurante["ativo"] else "Desativado"
        print(f"- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}")

    voltar_ao_menu_principal()

def alternar_estado_restaurante():
    """Função para ativar ou desativar um restaurante.
    
    Inputs:
    - Nome do restaurante a ser ativado/desativado

    Outputs:
    - Mensagem de sucesso ao ativar/desativar o restaurante
    - Se o restaurante não for encontrado, exibe uma mensagem de erro
    """
    exibir_subtitulo("Ativar/Desativar Restaurante")
    nome_restaurante = input("Digite o nome do restaurante que deseja ativar/desativar: ")
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante["nome"]:
            restaurante_encontrado = True
            restaurante["ativo"] = not restaurante["ativo"]
            mensagem = f"O restaurante {nome_restaurante} foi ativado com sucesso!" if restaurante["ativo"] else f"O restaurante {nome_restaurante} foi desativado com sucesso!"
            print(mensagem)

    if not restaurante_encontrado:
        print("O restaurante não foi encontrado") 

    voltar_ao_menu_principal()

def escolher_opcoes():
    """Função para escolher uma opção do menu principal.

    Inputs:
    - Opção escolhida pelo usuário

    Outputs:
    - Chama a função correspondente à opção escolhida
    - Se a opção for inválida, exibe uma mensagem de erro
    """
    try:
        opcao_escolhida = int(input("Escolha uma opção: "))

        if opcao_escolhida == 1:
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    """Função principal que executa o aplicativo."""
    os.system("cls")
    exibir_nome_programa()
    exibir_menu()
    escolher_opcoes()

if __name__ == "__main__":
    main()