class Usuario:
    def __init__(self, nome: str, email: str, telefone: str, cidade: str, id: int = None):
        self.id = id
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.cidade = cidade

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "telefone": self.telefone,
            "cidade": self.cidade
        }