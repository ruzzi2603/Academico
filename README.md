# 🎓 Academic·Edu — Sistema Acadêmico
**IFSULDEMINAS Campus Muzambinho | Disciplina: PSOO**

Sistema acadêmico completo desenvolvido com Python, Django e PostgreSQL,
com design moderno dark theme.

---

## ✅ Pré-requisitos — O que você precisa instalar

### 1. Python 3.11.5
- Baixe em: https://www.python.org/downloads/release/python-3115/
- Durante a instalação, marque **"Add Python to PATH"**
- Verifique: `python --version`

### 2. PostgreSQL 16 (ou 15)
- Baixe em: https://www.postgresql.org/download/
- Durante a instalação, defina a senha do usuário `postgres` como `123456`
  (ou altere no arquivo `config/settings.py` depois)
- Verifique se o pgAdmin foi instalado junto

### 3. Git
- Baixe em: https://git-scm.com/downloads
- Verifique: `git --version`

### 4. Visual Studio Code (recomendado)
- Baixe em: https://code.visualstudio.com/
- Extensões recomendadas: Python (Microsoft) + Material Icon Theme

---

## 🚀 Passo a passo para rodar o projeto

### Passo 1 — Crie o banco de dados no pgAdmin

1. Abra o **pgAdmin**
2. Clique em **Servers → PostgreSQL 16**
3. Senha padrão: `123456`
4. Clique com botão direito em **Databases → Create → Database**
5. Nome do banco: `sistema_academico`
6. Clique em **Save**

---

### Passo 2 — Abra o projeto no VS Code

1. Extraia a pasta `sistema_academico` onde preferir
2. Abra o VS Code
3. Abra a pasta: `File → Open Folder → selecione "sistema_academico"`

---

### Passo 3 — Abra o terminal (Command Prompt)

No VS Code pressione `Ctrl + Shift + '`
Clique na setinha ▼ e selecione **Command Prompt** (não PowerShell)

---

### Passo 4 — Crie e ative o ambiente virtual

```cmd
python -m venv .venv
cd .venv\Scripts
activate
cd ..\..
```

Você deve ver `(.venv)` no início do terminal.

---

### Passo 5 — Instale as dependências

```cmd
pip install django==5.0.2 psycopg2 pillow
```

---

### Passo 6 — Aplique as migrações (cria as tabelas no banco)

```cmd
py manage.py makemigrations
py manage.py migrate
```

---

### Passo 7 — Crie um superusuário (admin)

```cmd
py manage.py createsuperuser
```

- Usuário: `admin`
- E-mail: (pressione Enter para pular)
- Senha: `123` (confirme com `y` se reclamar que é curta)

---

### Passo 8 — Inicie o servidor

```cmd
py manage.py runserver
```

---

### Passo 9 — Acesse no navegador

| URL | O que é |
|-----|---------|
| http://127.0.0.1:8000/ | Dashboard principal |
| http://127.0.0.1:8000/admin/ | Painel administrativo |
| http://127.0.0.1:8000/pessoas/ | Lista de pessoas |
| http://127.0.0.1:8000/cursos/ | Lista de cursos |
| *(e todos os outros módulos)* | |

---

## 📦 Estrutura do projeto

```
sistema_academico/
├── config/
│   ├── settings.py      ← Configurações do Django
│   └── urls.py          ← Rotas principais
├── app/
│   ├── models.py        ← Todos os modelos (tabelas do banco)
│   ├── views.py         ← Lógica de cada página
│   ├── admin.py         ← Configuração do admin (com Inlines)
│   ├── static/
│   │   ├── css/style.css  ← Design dark theme personalizado
│   │   └── js/main.js     ← Animações e interatividade
│   └── templates/
│       ├── base.html      ← Template base (navbar, footer)
│       ├── index.html     ← Dashboard
│       ├── pessoas.html
│       ├── cursos.html
│       └── ...            ← Um HTML por módulo
├── manage.py
├── requirements.txt
└── README.md
```

---

## 📋 Módulos implementados (Requisitos RF01–RF15)

| RF | Módulo | URL |
|----|--------|-----|
| RF01 | Pessoas | /pessoas/ |
| RF02 | Ocupações | /ocupacoes/ |
| RF03 | Instituições de Ensino | /instituicoes/ |
| RF04 | Áreas do Saber | /areas/ |
| RF05 | Cursos | /cursos/ |
| RF06 | Turmas | /turmas/ |
| RF07 | Disciplinas | /disciplinas/ |
| RF08 | Matrículas | /matriculas/ |
| RF09 | Avaliações | /avaliacoes/ |
| RF10 | Frequências | /frequencias/ |
| RF11 | Turnos | /turnos/ |
| RF12 | Cidades | /cidades/ |
| RF13 | Ocorrências | /ocorrencias/ |
| RF14 | Cursos × Disciplinas | /curso-disciplinas/ |
| RF15 | Tipos de Avaliação | /tipos-avaliacao/ |

---

## ⚙️ Inlines implementados no Admin

- Ocupação → lista Pessoas vinculadas
- Instituição → lista Cursos vinculados
- Área do Saber → lista Cursos vinculados
- Curso → lista Disciplinas vinculadas (CursoDisciplina)
- Disciplina → lista Avaliações vinculadas

---

## 🎨 Design

- Dark theme com paleta preta/cinza + ciano como accent
- Tipografia: Syne (display) + JetBrains Mono (corpo)
- Animações: fade-in staggerado nas tabelas e cards
- Busca em tempo real nas tabelas (tecla `/` para focar)
- Ordenação clicável por coluna
- Count-up animado nos números do dashboard
- Efeito glow no hero do dashboard

---

## ❗ Solução de problemas comuns

**Erro `psycopg2` não instala:**
```cmd
pip install psycopg2-binary
```

**Erro de conexão com o banco:**
- Verifique se o PostgreSQL está rodando
- Verifique se o banco `sistema_academico` foi criado
- Confira usuário/senha em `config/settings.py`

**Erro `No module named django`:**
- Verifique se o ambiente virtual está ativo (`.venv` no terminal)

**Porta 8000 ocupada:**
```cmd
py manage.py runserver 8001
```
