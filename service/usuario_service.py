from model.usuario import Usuario
from repository.usuario_repository import UsuarioRepository


class UsuarioService:

    def __init__(self):
        self.repository = UsuarioRepository()


    # ➕ CRIAR USUÁRIO
    def criar_usuario(self, nome, email, telefone, cidade):
        if not nome:
            raise ValueError("Nome é obrigatório")

        if "@" not in email:
            raise ValueError("Email inválido")

        if not telefone:
            raise ValueError("Telefone é obrigatório")

        if not cidade:
            raise ValueError("Cidade é obrigatória")

        usuario = Usuario(
            nome=nome,
            email=email,
            telefone=telefone,
            cidade=cidade
        )

        self.repository.salvar(usuario)


    # 📋 LISTAR USUÁRIOS
    def listar_usuarios(self):
        usuarios = self.repository.listar()

        return [u.to_dict() for u in usuarios]


    # 🔍 CONSULTAR USUÁRIO POR ID (SEU DIAGRAMA)
    def consultar_usuario(self, usuario_id):
        usuario = self.repository.buscar_por_id(usuario_id)

        if usuario:
            return usuario.to_dict()

        return None