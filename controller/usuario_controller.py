from service.usuario_service import UsuarioService


class UsuarioController:

    def __init__(self):
        self.service = UsuarioService()


    # CONSULTA (SEU DIAGRAMA)
    def request_consulta(self, usuario_id):
        usuario = self.service.consultar_usuario(usuario_id)

        if usuario:
            return usuario

        return None


    # LISTAR USUÁRIOS
    def listar_usuarios(self):
        return self.service.listar_usuarios()


    # CRIAR USUÁRIO (WEB)
    def criar_usuario_web(self, nome, email, telefone, cidade):
        self.service.criar_usuario(nome, email, telefone, cidade)