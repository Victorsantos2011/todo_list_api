# Todo List API
 
Backend REST desenvolvido em Python com **FastAPI**, **SQLAlchemy**, **Pydantic**, **JWT** e **pandas** durante a UC 2 (Construir aplicações back-end) do curso Desenvolvedor Full Stack — SENAC Minas Gerais.
 
---
 
## Arquitetura em Camadas
 
O projeto separa responsabilidades em camadas bem definidas:
 
- **`app/core/`**: configuração via variáveis de ambiente (`.env`), segurança (hash de senha com Bcrypt e tokens JWT), utilitários de data UTC e exceções de domínio.
- **`app/db/`**: engine, sessão e criação de tabelas com SQLAlchemy.
- **`app/models/`**: entidades de domínio (`Usuario` e `Tarefa`) e enumerações (`StatusTarefa`, `PrioridadeTarefa`, `CampoOrdenacao`, `Ordem`), concentrando regras de negócio como a **RN-03** (`concluir` e `reabrir`).
- **`app/repositories/`**: única camada que executa consultas SQL (`UsuarioRepositorio` e `TarefaRepositorio`), com filtros, ordenação e paginação.
- **`app/services/`**: orquestração das regras de negócio (`UsuarioServico`, `TarefaServico`) e análises de produtividade com `pandas` (`AnalyticsServico`).
- **`app/schemas/`**: contratos de entrada e saída (Pydantic) com conversão automática entre `snake_case` (Python) e `camelCase` (JSON).
- **`app/api/`**: roteadores FastAPI (`/usuarios` e `/tasks`), injeção de dependências e documentação interativa.
 
---
 
## Pré-requisitos e Instalação
 
1. **Python 3.13+** instalado.
2. Clone o repositório e entre na pasta do projeto:
   ```bash
   git clone <url-do-repositorio>
   cd todo_list_api
 