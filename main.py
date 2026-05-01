from controller.usuario_controller import UsuarioController
from view.usuario_view import UsuarioView


def main():
    controller = UsuarioController()
    view = UsuarioView()

    while True:
        view.mostrar_menu()
        opcao = input("Opção: ")

        if opcao == "1":
            nome, email = view.obter_dados_usuario()
            controller.criar_usuario_web(nome, email, "000", "cidade")
            view.mostrar_mensagem("Usuário criado!")

        elif opcao == "2":
            usuarios = controller.listar_usuarios()
            view.mostrar_usuarios(usuarios)

        elif opcao == "0":
            break

        else:
            view.mostrar_mensagem("Opção inválida")


if __name__ == "__main__":
    main()