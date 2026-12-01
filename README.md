# 📖 Grimório de RPG

> Um site desenvolvido em **Django** para gerir fichas, regras e personagens de RPG.

## ✨ O que o site faz

- 🧙 **Lista os personagens e grimórios** cadastrados
- 🔎 **Abre a página de detalhes** de cada item
- ⭐ **Dá estrelas/pontos** aos registos (guardados no banco de dados)
- ➕ **Cadastra novos itens**, com um formulário validado pelo Django
- 🎟️ **Conta quantas visitas** fizeste ao site (usando a sessão)

---

## 🧱 Bases tecnológicas praticadas

| Base | Onde aparece no projeto |
|---|---|
| **Renderização de HTML** | `render()` transforma templates em páginas |
| **Templates e estilização** | `base.html`, `home.html` e `style.css` |
| **Componentes** | `_card.html` e `_menu.html` com `{% include %}` |
| **Estados** | Banco de dados (registos e estrelas) e sessão (entradas) |
| **Roteamento e navegação** | `urls.py`, rotas com parâmetro e `{% url %}` |
| **Formulários e validação** | `JogoForm` com regras de limpeza de dados |

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/) 3.10+
- [Django](https://www.djangoproject.com/)
- HTML, CSS e SQLite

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

# 5. (Opcional) Crie um usuário administrador
python manage.py createsuperuser

# 6. Inicie o servidor
python manage.py runserver

```

Abra **http://127.0.0.1:8000** no navegador para ver o projeto em funcionamento!

---

## 🗺️ Rotas do site

| Endereço | O que mostra | Apelido (`name`) |
| --- | --- | --- |
| `/` | Página inicial / Lista | `home` |
| `/jogo/<id>/` | Detalhes do item | `detalhe` |
| `/jogo/<id>/estrela/` | Adiciona uma estrela (POST) | `estrela` |
| `/novo/` | Formulário de cadastro | `cadastrar` |
| `/admin/` | Painel administrativo | — |

---

## 📁 Estrutura do projeto

```
grimorio-rpg/
├── manage.py
├── grimorio/                # Configurações do projeto
│   ├── settings.py
│   └── urls.py
└── personagens/             # App principal
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── forms.py
    ├── admin.py
    ├── templates/personagens/
    │   ├── base.html
    │   ├── home.html
    │   ├── detalhe.html
    │   ├── cadastrar.html
    │   ├── _card.html
    │   └── _menu.html
    └── static/personagens/
        └── style.css

```

```
