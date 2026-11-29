# Login ClinAi em Django

Tela de autenticação do Projeto Integrador ClinAi, construída com Django. A implementação cobre o acesso por e-mail, separa os perfis de paciente e médico, registra a sessão no banco e apresenta os dados consultados após a autenticação.

## O que está incluído

- Tela de login em `/entrar/`, com e-mail, senha e tipo de acesso.
- Validação das credenciais na tabela de usuários do Django, com senha armazenada por hash.
- Perfil ClinAi (`Paciente` ou `Médico`) associado ao usuário no banco.
- Sessão persistida pelo mecanismo de sessões do Django.
- Página protegida em `/inicio/` que apresenta o resultado do acesso e dados do usuário.
- Encerramento da sessão por formulário `POST` em `/sair/`.
- Administração dos usuários em `/admin/` e dos perfis em `/admin/accounts/perfilclinai/`.
- Banco SQLite para desenvolvimento, sem credenciais de banco externo.

O formulário não cria contas e não recupera senhas. Essas operações ficam fora do escopo desta tela; a equipe pode cadastrar usuários pelo admin do Django.

## Executar localmente

Requer Python 3.10 ou superior.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abra `http://127.0.0.1:8000/entrar/`. Ao criar o superusuário, informe o e-mail que será usado na tela. O perfil novo começa como paciente. Para alterar o perfil para médico, entre em `/admin/` e atualize o registro em **Perfis ClinAi**.

## Banco de dados

No desenvolvimento, o SQLite grava os usuários na tabela `auth_user`, os perfis em `accounts_perfilclinai` e as sessões em `django_session`. O login consulta o usuário pelo e-mail, compara a senha com o hash guardado pelo Django, registra `last_login` e cria a sessão. Nenhuma senha em texto puro é gravada.

Para rodar em outro ambiente, defina `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` e `DJANGO_ALLOWED_HOSTS`. `DJANGO_DEBUG=0` ativa redirecionamento HTTPS e cookies seguros; use essa opção somente atrás de HTTPS.

## Estrutura

```text
clinai_login/         Configurações e rotas principais
accounts/             Formulário, autenticação, perfil e views
templates/accounts/   Tela de login e confirmação de acesso
static/css/           Estilos responsivos da ClinAi
```

## Entrega individual

Consulte [`docs/ENTREGA_INDIVIDUAL.md`](docs/ENTREGA_INDIVIDUAL.md) para a descrição da tela, dados consultados e locais destinados às capturas de evidência.

