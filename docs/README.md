# Sistema de Usuários - MVC + Service + Repository

## Descrição
Projeto desenvolvido em Python utilizando arquitetura em camadas:

- MVC (Model, View, Controller)
- Service Layer
- Repository Pattern
- Banco de dados SQLite
- Interface Web com Flask

---

## Estrutura do Projeto

caso2-aula-30-04/
├── controller/
├── service/
├── repository/
├── model/
├── view/
├── db/
├── docs/
└── main.py

---

## Camadas

### Model
Representa os dados da aplicação.

### Repository
Responsável pelo acesso ao banco de dados SQLite.

### Service
Contém as regras de negócio e validações.

### Controller
Intermedia a comunicação entre View e Service.

### View
- Terminal (original do documento)
- Web (Flask)

---

## Funcionalidades

- Criar usuário
- Listar usuários
- Consultar usuário por ID

---

## Tecnologias

- Python 3
- SQLite
- Flask

---

## Como Executar

### 1. Instalar dependências
pip install flask

### 2. Rodar o projeto
python main.py

### 3. Acessar API

Listar usuários:
GET http://localhost:5000/usuarios

Consultar por ID:
GET http://localhost:5000/usuarios/1

Criar usuário:
POST http://localhost:5000/usuarios

Body JSON:
{
  "nome": "Luis",
  "email": "luis@email.com",
  "telefone": "11999999999",
  "cidade": "São Paulo"
}

---

## Diagramas

Os diagramas estão disponíveis na pasta docs:

- Diagrama de Classes
- Diagrama de Sequência (Consulta)

---

## Observações

O projeto mantém duas interfaces:

- View terminal (original)
- View web com Flask

Ambas utilizam a mesma lógica de negócio.

## comandos
- http://127.0.0.1:5000/criar-teste
- http://127.0.0.1:5000/usuarios


