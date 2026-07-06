 Vulnerability Tracker API 

Uma API RESTful desenvolvida para gestão de cenários de Application Security (AppSec) e programas de Bug Bounty. O sistema permite o mapeamento de ativos tecnológicos e o registro detalhado de falhas de segurança, simulando um fluxo real de auditoria e gestão de riscos.

##  Tecnologias e Arquitetura
A stack escolhida prioriza alta performance, tipagem forte e facilidade de deploy:
* **Python 3.11**
* **FastAPI:** Framework moderno com geração nativa de especificações OpenAPI (Swagger).
* **Pydantic:** Validação rigorosa de payloads e consistência de dados.
* **SQLite:** Banco de dados relacional embutido para execução sem dependências externas.
* **Docker:** Containerização completa da aplicação.

##  Domínios da Aplicação (Apps)
A arquitetura foi separada em dois domínios relacionais:
* **Targets (Alvos):** Mapeamento do escopo de testes (ex: Sistemas Web, Servidores, Domínios).
* **Findings (Achados/Vulnerabilidades):** Registro das falhas exploradas (ex: SQL Injection, XSS, falhas de lógica), classificadas por severidade e vinculadas com integridade referencial a um Target específico.

##  Executando a Aplicação via Docker (Avaliação)

A aplicação foi integralmente containerizada e publicada no Docker Hub para facilitar a avaliação.

1. Certifique-se de ter o Docker instalado e rodando em sua máquina.
2. Execute o comando abaixo no terminal para baixar a imagem e subir o container:

\`\`\`bash
docker run -p 8000:8000 -d jotaa08/vulnerability-tracker-final
\`\`\`

##  Executando Localmente (Desenvolvimento)

Caso deseje rodar a aplicação através do código-fonte:
1. Clone o repositório.
2. Crie um ambiente virtual e instale as dependências:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`
3. Inicie o servidor ASGI:
   \`\`\`bash
   uvicorn main:app --reload
   \`\`\`

##  Documentação Interativa (Swagger UI)

Com o servidor ou container em execução, acesse o navegador para utilizar a interface gráfica interativa gerada automaticamente:
👉 **http://localhost:8000/docs**

Através desta interface é possível realizar testes práticos em todas as rotas (GET, POST, PATCH, DELETE) validando o CRUD e o comportamento do relacionamento entre Targets e Findings.
