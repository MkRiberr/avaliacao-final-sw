# Avaliação prática — SW II

## Integrantes
- Mark Ribeiro
- Lucca Machado

## Sobre o projeto
API REST em Flask para gerenciamento de tarefas, com autenticação JWT
(Flask-JWT-Extended) e testes automatizados com Pytest. Os dados ficam em
memória (perdidos ao reiniciar).

## Como executar (Windows / PowerShell)
Abra a pasta do projeto no VS Code e execute no terminal:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

A API ficará em http://127.0.0.1:5000. Mantenha esse terminal aberto para usar
Bruno/Postman. Para parar, pressione Ctrl+C.

Em Linux/macOS, use `python3 -m venv .venv` e `.venv/bin/python` no lugar do
executável acima.

## Como executar os testes
Em outro terminal, na mesma pasta:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Os testes criam sua própria aplicação e não precisam do servidor aberto.
Resultado: 8 testes passando. A captura de tela está em `prints/pytest.png`.

## Credenciais de demonstração
- Usuário: `aluno`
- Senha: `123456`

## Descrição das rotas
| Método | Rota | Auth | Sucesso | Erros |
| --- | --- | --- | --- | --- |
| POST | /login | Não | 200 `{"access_token": "..."}` | 401 credenciais incorretas; 400 corpo inválido |
| GET | /tarefas | Não | 200 lista de tarefas | — |
| POST | /tarefas | Sim (Bearer) | 201 tarefa criada | 401 sem token/token inválido; 400 título ausente, vazio ou só espaços |

POST /login — corpo JSON:
```json
{"usuario": "aluno", "senha": "123456"}
```

POST /tarefas — cabeçalho `Authorization: Bearer SEU_TOKEN` e corpo JSON:
```json
{"titulo": "Revisar os testes da API"}
```

Exemplo de tarefa criada: `{"id": 2, "titulo": "Revisar os testes da API", "situacao": "pendente"}`

## Decisões da dupla
- **Login:** a senha digitada é conferida com `check_password_hash` contra o
  hash armazenado. Usuário inexistente e senha errada retornam a mesma
  mensagem (401), para não revelar quais usuários existem.
- **Proteção:** `POST /tarefas` usa `@jwt_required()`; sem token (ou token
  inválido/expirado) a resposta é 401.
- **Validação:** o título deve ser texto e não pode ser vazio nem só espaços
  (400). O título é salvo sem espaços nas pontas (`strip()`).
- **ID único:** maior ID atual + 1 (ou 1 se a lista estiver vazia).
- **Testes:** cada aplicação de teste cria sua própria lista de tarefas, então
  os testes não interferem entre si.

## Limites deste projeto didático
Dados em memória são perdidos ao reiniciar. As tarefas são compartilhadas entre
os usuários autenticados. Credenciais e chave local são apenas para
demonstração: não publicar como serviço de produção.
