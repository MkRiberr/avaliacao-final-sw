# Avaliação prática — SW II

## Integrantes
- Mark Ribeiro
- Lucca Machado

## Sobre o projeto
API REST em Flask para gerenciamento de tarefas, com autenticação JWT
(Flask-JWT-Extended) e testes automatizados com Pytest. Os dados ficam em
memória (perdidos ao reiniciar).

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

## Descrição das rotas
| Método | Rota | Auth | Sucesso | Erros |
| --- | --- | --- | --- | --- |
| POST | /login | Não | 200 `{"access_token": "..."}` | 401 credenciais incorretas; 400 corpo inválido |
| GET | /tarefas | Não | 200 lista de tarefas | — |
| POST | /tarefas | Sim (Bearer) | 201 tarefa criada | 401 sem token/token inválido; 400 título ausente, vazio ou só espaços |

Exemplo de tarefa: `{"id": 2, "titulo": "Revisar os testes da API", "situacao": "pendente"}`

## Desafio
Complete a API de tarefas e os testes em quatro aulas de 50 minutos, em dupla.
O projeto é uma base intencionalmente incompleta: os TODOs são parte da avaliação.

## Preparação (Windows / PowerShell)
Abra esta pasta no VS Code e execute no terminal:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

A API ficará em http://127.0.0.1:5000. Mantenha esse terminal aberto para usar
Bruno/Postman. Para parar, pressione Ctrl+C. Não é necessário ativar o ambiente.

Em Linux/macOS, use `python3 -m venv .venv` e substitua o executável dos
comandos seguintes por `.venv/bin/python`.

## Executar os testes
Em outro terminal, na mesma pasta:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Os testes criam sua própria aplicação: não precisam do servidor aberto.
Inicialmente, há um teste pronto e sete casos pendentes que falham
intencionalmente (o teste de título executa três exemplos).
Não apague os testes pendentes: substitua cada `pytest.fail(...)` pela sua
implementação e pelas verificações solicitadas nos comentários.

## Credenciais de demonstração
- Usuário: `aluno`
- Senha: `123456`

A senha já é armazenada como hash. Não compare a senha digitada diretamente
com o hash: utilize `check_password_hash`.

## Roteiro
1. Aula 1: executar a base e completar a validação do login e geração do JWT.
2. Aula 2: proteger POST /tarefas e implementar validação e cadastro.
3. Aula 3: completar os testes, executar o Pytest e corrigir os erros.
4. Aula 4: finalizar este README e demonstrar a API à professora.

## Contrato da API
| Método | Rota | Resultado esperado |
| --- | --- | --- |
| POST | /login | 200 e access_token, ou 401 para credenciais incorretas |
| GET | /tarefas | 200 e lista de tarefas |
| POST | /tarefas | 201 e tarefa criada; exige JWT |

POST /login — corpo JSON:
```json
{"usuario": "aluno", "senha": "123456"}
```

POST /tarefas — corpo JSON:
```json
{"titulo": "Revisar os testes da API"}
```

No Bruno/Postman, selecione corpo JSON e utilize Content-Type: application/json.
Para cadastrar, adicione o cabeçalho `Authorization: Bearer SEU_TOKEN`.
Título ausente, vazio ou só com espaços: 400. Sem token: 401.
O identificador deve ser único e a situação inicial deve ser `pendente`.

## O que já está pronto
Configuração do Flask/JWT, hash do usuário, dados iniciais, consulta de tarefas,
tratamento de erros do JWT, fixtures e um teste de consulta.
As rotas incompletas retornam 501 até serem implementadas.

## Limites deste projeto didático
Dados em memória são perdidos ao reiniciar. As tarefas são compartilhadas entre
os usuários autenticados; não há separação por proprietário.
Credenciais e chave local são apenas para demonstração. Não publicar esta base
como serviço de produção. O modo debug é destinado à execução local.

