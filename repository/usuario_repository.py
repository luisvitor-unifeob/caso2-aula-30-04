from db.database import get_connection
from model.usuario import Usuario


class UsuarioRepository:

    # ➕ SALVAR USUÁRIO
    def salvar(self, usuario: Usuario):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO usuarios (nome, email, telefone, cidade)
            VALUES (?, ?, ?, ?)
            """,
            (usuario.nome, usuario.email, usuario.telefone, usuario.cidade)
        )

        conn.commit()
        conn.close()


    # 📋 LISTAR TODOS
    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT id, nome, email, telefone, cidade FROM usuarios")
        rows = cursor.fetchall()

        conn.close()

        return [
            Usuario(
                id=r[0],
                nome=r[1],
                email=r[2],
                telefone=r[3],
                cidade=r[4]
            )
            for r in rows
        ]


    # 🔍 BUSCAR POR ID (DO SEU DIAGRAMA)
    def buscar_por_id(self, usuario_id: int):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, nome, email, telefone, cidade FROM usuarios WHERE id = ?",
            (usuario_id,)
        )

        row = cursor.fetchone()
        conn.close()

        if row:
            return Usuario(
                id=row[0],
                nome=row[1],
                email=row[2],
                telefone=row[3],
                cidade=row[4]
            )

        return None