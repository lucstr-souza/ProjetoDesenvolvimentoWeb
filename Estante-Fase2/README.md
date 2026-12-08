# Estante — Fase 2

**Sua biblioteca, seu ritmo.** Aplicação web para organização de bibliotecas pessoais e acompanhamento do hábito de leitura.

A Fase 2 foi construída com base nos documentos da Fase 1 presentes em `docs/`, preservando o domínio Estante, a integração Open Library, o modelo de dados e a arquitetura em camadas.

## Funcionalidades implementadas

- Cadastro, login e logout com autenticação Django e senha armazenada com hash.
- Isolamento de livros, sessões e metas por usuário.
- CRUD de livros e biblioteca pessoal; busca por título/autor e filtros por status, gênero e nota.
- Pesquisa na Open Library com timeout e tratamento de indisponibilidade; cadastro manual permanece disponível.
- Status Quero ler, Lendo, Lido e Abandonado; avaliação de 1 a 5 estrelas.
- Registro de sessões, páginas e tempo; cálculo do progresso.
- Meta anual e painel com indicadores.
- Relatório com filtros por ano, exportação CSV e impressão.
- API REST `/api/v1/` com recursos de livros, leituras, sessões e metas; schema OpenAPI e Swagger.
- Testes automatizados iniciais, Docker, configuração de produção e workflow SAST.

## Tecnologias

Python 3.12+, Django 5.x, Django REST Framework, drf-spectacular, PostgreSQL (produção/Docker), SQLite (execução local), HTML, CSS, JavaScript, Open Library API, Bandit e OWASP ZAP.

## Executar localmente

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env  # Windows; no Linux/macOS: cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/`. Para utilizar PostgreSQL via Docker, configure `.env` e execute `docker compose up --build`.

## Variáveis de ambiente

| Variável | Finalidade |
|---|---|
| `SECRET_KEY` | Chave secreta Django (obrigatória e forte em produção) |
| `DEBUG` | `False` em produção |
| `ALLOWED_HOSTS` | Hosts permitidos, separados por vírgula |
| `DATABASE_URL` | URL de conexão PostgreSQL; vazia usa SQLite local |
| `CSRF_TRUSTED_ORIGINS` | Origens HTTPS confiáveis, separadas por vírgula |
| `OPEN_LIBRARY_TIMEOUT` | Timeout da consulta externa em segundos |

Nunca envie `.env`, credenciais ou banco com dados pessoais ao GitHub.

## API REST

Base local: `http://127.0.0.1:8000/api/v1/`

| Recurso | Endpoint | Métodos |
|---|---|---|
| Livros | `/livros/` | GET, POST, GET id, PUT/PATCH, DELETE |
| Leituras | `/leituras/` | GET, POST, GET id, PUT/PATCH, DELETE |
| Sessões | `/sessoes-leitura/` | GET, POST, GET id, PUT/PATCH, DELETE |
| Metas | `/metas/` | GET, POST, GET id, PUT/PATCH, DELETE |

A API exige autenticação. Os dados retornados são limitados ao usuário autenticado. Filtros de leituras: `?status_leitura=lendo`, `?nota=5`; busca de livros/leituras: `?search=termo`. Paginação padrão: 20 itens.

- Swagger UI: `/api/docs/`
- Redoc: `/api/redoc/`
- OpenAPI JSON: `/api/schema/`

A autenticação de API usa sessão ou HTTP Basic para facilitar testes acadêmicos; em produção, recomenda-se habilitar HTTPS e avaliar token/JWT conforme a necessidade do grupo.

## Segurança e testes

```bash
python manage.py check
python manage.py test
bandit -r accounts library integrations api reports config
```

O workflow GitHub Actions executa testes e Bandit. O roteiro de DAST autorizado com OWASP ZAP está em `docs/seguranca/PLANO_SAST_DAST.md`. Relatórios reais precisam ser gerados e versionados pelo grupo após executar as ferramentas. Nunca testar sistemas de terceiros.

## Publicação

Configurar `DEBUG=False`, `SECRET_KEY`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` e `DATABASE_URL` no provedor. A aplicação inclui Gunicorn e WhiteNoise para servir arquivos estáticos. A URL pública e a documentação publicada da API devem ser adicionadas aqui após o deploy.

- Aplicação publicada: **pendente de deploy**
- Documentação API publicada: **pendente de deploy**
- Situação: implementação inicial da Fase 2; validação final, SAST/DAST e hospedagem pendentes.

## Documentação herdada da Fase 1

Consulte `docs/visao`, `docs/arquitetura`, `docs/casos-de-uso`, `docs/banco-de-dados`, `docs/api`, `docs/class`, `docs/planejamento` e `docs/prototipos`.

## Equipe

- Isabella Silva e Sena
- Luísa Castro Souza
- Maria Eduarda Almeida Campelo

## Licença

Projeto acadêmico. Uso e redistribuição conforme orientação da disciplina e atribuições das bibliotecas utilizadas.
