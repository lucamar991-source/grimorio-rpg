# 📖 Grimório de RPG

> Um site desenvolvido em **Django** para gerir fichas e personagens de RPG.

## ✨ O que o site faz

- 🧙 **Estrutura base em Django** configurada e pronta a executar
- 🗂️ **Gestão de personagens e modelos** definidos no banco de dados
- ⚙️ **Painel administrativo** integrado para controlo de registos

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/) 3.10 ou superior
- [Django](https://www.djangoproject.com/)
- SQLite (banco de dados integrado)

---

## 🚀 Como rodar o projeto

```bash
# 1. Clone o repositório
git clone [https://github.com/lucamar991-source/grimorio-rpg.git](https://github.com/lucamar991-source/grimorio-rpg.git)
cd grimorio-rpg

# 2. Crie e ative o ambiente virtual
python -m venv venv
# No Windows:
venv\Scripts\activate

# 3. Instale as dependências
pip install django

# 4. Prepare o banco de dados
python manage.py makemigrations
python manage.py migrate

# 5. Crie um usuário administrador para o painel
python manage.py createsuperuser

# 6. Inicie o servidor
python manage.py runserver

```

Abra **http://127.0.0.1:8000** ou **http://127.0.0.1:8000/admin** no navegador.

---

## 📁 Estrutura do projeto

```
grimorio-rpg/
├── manage.py
├── grimorio/                # Configurações do projeto
│   ├── settings.py
|   ├── urls.py
└── personagens/             # App principal
    ├── models.py
    ├── views.py
    ├── admin.py
    └── apps.py

```
