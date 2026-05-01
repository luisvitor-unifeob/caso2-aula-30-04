from flask import Flask, jsonify, request

class UsuarioViewWeb:
    def __init__(self, controller):
        self.app = Flask(__name__)
        self.controller = controller
        self._configurar_rotas()

    def _configurar_rotas(self):

        # LISTAR USUÁRIOS
        @self.app.route("/usuarios", methods=["GET"])
        def listar_usuarios():
            usuarios = self.controller.listar_usuarios()
            return jsonify(usuarios)

        # BUSCAR POR ID
        @self.app.route("/usuarios/<int:id>", methods=["GET"])
        def buscar_usuario(id):
            usuario = self.controller.request_consulta(id)
            if not usuario:
                return jsonify({"erro": "Usuário não encontrado"}), 404
            return jsonify(usuario)

        # CRIAR USUÁRIO (POST)
        @self.app.route("/usuarios", methods=["POST"])
        def criar_usuario():
            data = request.get_json()

            self.controller.criar_usuario_web(
                data["nome"],
                data["email"],
                data["telefone"],
                data["cidade"]
            )

            return jsonify({"mensagem": "Usuário criado com sucesso"})

        # CRIAR 5 USUÁRIOS DE TESTE
        @self.app.route("/criar-teste", methods=["GET"])
        def criar_teste():
            usuarios = [
                ("Luis Miguel", "luis.miguel@email.com", "11987654321", "São Paulo"),
                ("Ana Souza", "ana.souza@email.com", "21991234567", "Rio de Janeiro"),
                ("João Silva", "joao.silva@email.com", "31999887766", "Belo Horizonte"),
                ("Maria Oliveira", "maria.oliveira@email.com", "71995554433", "Salvador"),
                ("Pedro Santos", "pedro.santos@email.com", "41993332211", "Curitiba"),
            ]

            for u in usuarios:
                try:
                    self.controller.criar_usuario_web(*u)
                except:
                    pass

            return jsonify({"mensagem": "5 usuários criados"})

    def run(self):
        self.app.run(debug=True)