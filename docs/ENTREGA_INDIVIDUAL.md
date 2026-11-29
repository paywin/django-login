# Entrega individual — Login ClinAi

**Integrante responsável:** preencher com o nome da pessoa que fará a entrega.

## Tela desenvolvida

**Nome:** Entrar — ClinAi  
**Funcionalidade:** autenticar pacientes e médicos pelo e-mail e senha, conferindo também o tipo de perfil selecionado. Credenciais inválidas retornam uma mensagem de erro; credenciais válidas abrem uma área protegida e iniciam uma sessão Django.

## Implementação

A tela usa a `LoginView` e o `AuthenticationForm` do Django, personalizados para receber e-mail e perfil. O backend de autenticação procura o usuário no banco SQLite, confere a senha com o hash salvo e rejeita perfis divergentes. O modelo `PerfilClinAi` relaciona cada conta a um tipo de acesso (`Paciente` ou `Médico`). A sessão é gerenciada pelas tabelas do Django. A página protegida mostra e-mail, perfil, data de criação da conta e horário do último acesso.

Os dados consultados ficam em `auth_user` e `accounts_perfilclinai`; o acesso autenticado cria/atualiza a sessão em `django_session`. O campo `last_login` também é atualizado após o login. A senha nunca é exibida nem salva em texto puro.

## Evidências

Depois de executar o projeto conforme o `README.md`, capturar:

1. A tela de login em `/entrar/`.
2. A página `/inicio/` após autenticar uma conta de demonstração, mostrando o perfil e os dados carregados do banco.
3. Opcionalmente, a lista de usuários e perfis no admin do Django, sem mostrar senhas.

Salve as capturas em `outputs/` com os nomes `login-clinai.png` e `acesso-confirmado.png`. Antes de entregar, substitua o nome do integrante acima.
