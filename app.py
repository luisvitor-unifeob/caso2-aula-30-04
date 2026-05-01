from controller.usuario_controller import UsuarioController
from view.usuario_view_web import UsuarioViewWeb


def main():
    controller = UsuarioController()
    view = UsuarioViewWeb(controller)
    view.run()


if __name__ == "__main__":
    main()