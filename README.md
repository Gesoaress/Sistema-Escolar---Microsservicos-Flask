# 🏫 Projeto de Gerenciamento Escolar — Microsserviços Flask + Docker  

Este é um **projeto acadêmico** desenvolvido por **Geovane Soares** e **Richard Ferreira**, com o objetivo de aplicar conceitos de **arquitetura de microsserviços**, **integração entre APIs** e **containerização com Docker** em um ambiente prático e funcional.

O sistema implementa um modelo completo de **gestão escolar** com três serviços principais: **Gerenciamento**, **Reservas** e **Atividades/Notas**.

---

## 🧩 Estrutura de Microsserviços

| Serviço | Descrição | Porta | Swagger Docs |
|----------|------------|-------|---------------|
| **Gerenciamento** | Cadastro de Alunos, Professores e Turmas | 5000 | http://localhost:5000/docs |
| **Reservas** | Controle de Reservas de Salas de Aula | 5002 | http://localhost:5002/docs |
| **Atividades/Notas** | Controle de Atividades e Notas | 5003 | http://localhost:5003/docs |

---

## ⚙️ Tecnologias Utilizadas

<div align="left">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="40" title="Python"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/flask/flask-original.svg" width="40" title="Flask"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/docker/docker-original.svg" width="45" title="Docker"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/sqlalchemy/sqlalchemy-original.svg" width="40" title="SQLAlchemy"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/sqlite/sqlite-original.svg" width="40" title="SQLite"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" width="40" title="Git"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg" width="40" title="GitHub"/>
</div>

- **Python 3.11**  
- **Flask + Flask-RESTX (Swagger Docs)**  
- **SQLAlchemy + SQLite**  
- **Docker Compose**  
- **Requests (para comunicação entre microsserviços)**  

---

## 🧱 Estrutura de Pastas

```
Sistema-Escolar---Microsservicos-Flask/
├── gerenciamento/      # Serviço principal (alunos, professores, turmas)
├── reservas/           # Serviço de reservas de salas
├── atividades/         # Serviço de atividades e notas
├── docker-compose.yml  # Orquestração Docker
└── .env                # Variáveis de ambiente
```

---

## 🚀 Como Executar o Projeto

### 1️⃣ Clonar o repositório
```bash
git clone https://github.com/Gesoaress/Sistema-Escolar---Microsservicos-Flask.git
cd Sistema-Escolar---Microsservicos-Flask
```

### 2️⃣ Subir todos os serviços com Docker
```bash
docker compose up --build
```

Os três microsserviços serão inicializados automaticamente nas portas **5000**, **5002** e **5003**.

---

## 📡 Comunicação entre Serviços

Cada serviço se comunica via HTTP usando o módulo `requests`:

- **Atividades** → consulta o serviço de **Gerenciamento** para validar professores, turmas e alunos.  
- **Reservas** → consulta o serviço de **Gerenciamento** para confirmar a turma associada.  
- **Gerenciamento** → mantém as entidades principais (Aluno, Turma, Professor).

---

## 🧠 Modelagem das Entidades

### Serviço Gerenciamento
**Aluno**
- id, nome, idade, turma_id, data_nascimento

**Professor**
- id, nome, idade, materia, observacoes

**Turma**
- id, descricao, professor_id, ativo

---

### Serviço Reservas
**Reserva**
- id, num_sala, lab, data, turma_id

---

### Serviço Atividades/Notas
**Atividade**
- id, nome_atividade, descricao, peso_porcento, data_entrega, turma_id, professor_id

**Nota**
- id, nota, aluno_id, atividade_id

---

## 🧪 Testes via Swagger

| Serviço | Documentação Swagger |
|----------|----------------------|
| Gerenciamento | http://localhost:5000/docs |
| Reservas | http://localhost:5002/docs |
| Atividades | http://localhost:5003/docs |

Cada serviço possui endpoints CRUD completos, validados e documentados automaticamente com **Flask-RESTX**.

---

## 🧰 Exemplos de Requisições (JSON)

### Criar Aluno (Gerenciamento)
```json
{
  "nome": "Lucas Silva",
  "idade": 17,
  "turma_id": 1,
  "data_nascimento": "2008-09-12"
}
```

### Criar Professor
```json
{
  "nome": "Marcos Almeida",
  "idade": 35,
  "materia": "Matemática",
  "observacoes": "Professor titular"
}
```

### Criar Turma
```json
{
  "descricao": "3º Ano A",
  "professor_id": 1,
  "ativo": true
}
```

---

### Criar Reserva (Serviço de Reservas)
```json
{
  "num_sala": 101,
  "lab": true,
  "data": "2025-11-09",
  "turma_id": 1
}
```

---

### Criar Atividade (Serviço de Atividades)
```json
{
  "nome_atividade": "Trabalho de História",
  "descricao": "Apresentação sobre a Revolução Francesa",
  "peso_porcento": 20,
  "data_entrega": "2025-11-15",
  "turma_id": 1,
  "professor_id": 1
}
```

---

### Registrar Nota
```json
{
  "nota": 9.5,
  "aluno_id": 1,
  "atividade_id": 1
}
```

---

## 👨‍🎓 Projeto Acadêmico  

Este sistema foi desenvolvido como parte de um **projeto acadêmico prático**, com foco em:

- Arquitetura de Microsserviços  
- Desenvolvimento de APIs REST com Flask  
- Persistência de Dados com SQLAlchemy  
- Deploy e Orquestração com Docker Compose  
- Documentação com Swagger (Flask-RESTX)

---

## 🧑‍💻 Autores

**👨‍💻 Geovane Soares**  
💼 Estudante de Sistemas de Informação | DevOps | Python | Flask | Docker  
📧 E-mail: geovane.soares@outlook.com  
🔗 GitHub: [@Gesoaress](https://github.com/Gesoaress)

**👨‍💻 Richard Ferreira**  
💼 Estudante de Sistemas de Informação | Backend | Flask | SQLAlchemy  


