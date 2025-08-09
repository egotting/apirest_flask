# API RESTful com Flask e MongoDB (Docker Compose)

Este é um projeto de **API RESTful** desenvolvido em **Python** utilizando o framework **Flask** e o **MongoDB** como
banco de dados, rodando dentro de containers com **Docker Compose**.  
O objetivo é fornecer um CRUD simples para gerenciar usuários.

---

## 📌 Tecnologias Utilizadas

- **Python 3.10+**
- **Flask** (microframework web)
- **pymongo** (driver MongoDB para Python)
- **MongoDB** (banco de dados NoSQL)
- **Docker & Docker Compose**

---

## ⚙️ Configuração do Ambiente

### 1️⃣ Clonar o repositório

```bash
    git clone https://github.com/egotting/apirest_flask.git
    cd apirest_flask
```

2️⃣ Criar o arquivo requirements.txt

Exemplo:

```txt
    Flask==3.0.0
    flask-classful==0.14.2
    pymongo==4.6.1
```

Instalar dependências:

```bash
    pip install -r requirements.txt
```

🐳 Configuração do Docker Compose

Arquivo docker-compose.yml:

```yml
    services:
      mongodb:
        image: mongo
        container_name: mongodb
        restart: unless-stopped
        ports:
          - "27017:27017"
        environment:
          MONGO_INITDB_ROOT_USERNAME: admin
          MONGO_INITDB_ROOT_PASSWORD: admin
        volumes:
          - mongo_data:/data/db

    volumes:
      mongo_data:
```

Subir o container:

```bash
  docker compose up -d
```

## 🔌 Conexão com o MongoDB

No código Python, a conexão é feita assim:
```python
    from pymongo import MongoClient
    
    client = MongoClient("mongodb://admin:admin@localhost:27017/")
    db = client["Users"]
    collection = db["user_collection"]
```
▶️ Executando a API
```bash
  python Main.py
```