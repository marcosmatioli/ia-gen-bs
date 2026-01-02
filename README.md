# 🤖 Chat IA – Bradesco Seguros

> **LLM Local + RAG | FastAPI | Streaming em Tempo Real**

Este projeto é uma **prova de conceito de IA generativa** focada em **produtos da Bradesco Seguros**, utilizando um **LLM local via Ollama**, backend em **FastAPI**, arquitetura **RAG (Retrieval-Augmented Generation)** e uma **interface de chat responsiva**, inspirada em aplicativos de mensagem.

O objetivo é demonstrar, de forma prática, como construir uma aplicação de chat baseada em **LLMs locais**, com **respostas em streaming**, **classificação inteligente de perguntas** e **recuperação de conhecimento estruturado**, adequada para **estudos, provas de conceito e portfólio técnico**.

---

## 🚀 Funcionalidades

* 💬 Chat em tempo real com **streaming de respostas token a token**
* ⌨️ Indicador de **“Digitando…”** durante o processamento do modelo
* 📱 Interface web **responsiva**, inspirada em aplicativos de mensagem
* ⚡ Backend **assíncrono** com FastAPI
* 🧠 Integração com **LLM local via Ollama**
* 🏦 Modelo especializado em **produtos de seguros**
* 📚 **RAG (Retrieval-Augmented Generation)** para perguntas específicas sobre:

  * preços
  * coberturas
  * regras e detalhes técnicos
* 🧩 Classificação automática de perguntas:

  * perguntas gerais → conhecimento interno do modelo
  * perguntas específicas → pipeline RAG
* 🔍 **Query Expansion** para melhorar a recuperação de informações
* 🧱 Arquitetura modular, organizada e de fácil manutenção

> 💡 **Diferencial:** combinação de **streaming real de tokens** com **RAG inteligente**, que decide automaticamente quando usar apenas o conhecimento do modelo ou consultar documentos específicos.

---

## 🧠 Visão Geral da Arquitetura

```
Frontend (HTML / CSS / JS)
        ↓
FastAPI (Backend)
        ↓
Classificador de Perguntas
        ↓
┌── Pergunta Geral ──→ Modelo Ollama (conhecimento interno)
│
└── Pergunta Específica ──→ Pipeline RAG
                           ↓
                     Query Expansion
                           ↓
                     Retriever (ChromaDB)
                           ↓
                     Modelo Ollama
```

### 📌 Arquitetura RAG Inteligente

* **Classifier**: decide se a pergunta precisa de RAG
* **Query Expansion**: reescreve consultas para melhorar a busca
* **Retriever**: recupera contexto relevante no ChromaDB
* **Prompt Builder**: constrói prompts adequados para cada cenário

**Observações importantes:**

* O modelo roda **100% localmente** via Ollama
* Os **pesos do modelo não fazem parte do repositório**
* Nenhuma API externa é utilizada

---

## 📦 Tecnologias Utilizadas

* **Python 3.10+**
* **FastAPI** – API backend
* **Uvicorn** – Servidor ASGI
* **Ollama** – Execução local de LLMs
* **LangChain** – Framework para aplicações com LLMs
* **ChromaDB** – Banco de dados vetorial
* **HTML / CSS / JavaScript** – Interface web

---

## 📁 Estrutura do Projeto

```
backend/
├── rag/                  # Módulo RAG
│   ├── classifier.py     # Classificação de perguntas
│   ├── prompt_builder.py # Construção dinâmica de prompts
│   ├── query_expansion.py# Expansão de consultas
│   ├── retriever.py      # Recuperação no ChromaDB
│   ├── ingest.py         # Ingestão de documentos
│   └── financial_rules.py# Regras e cálculos financeiros
├── chroma_db/            # Banco de dados vetorial
├── docs/                 # Documentos para ingestão
├── frontend/             # Interface web
├── ollama/               # Configuração do modelo
└── main.py               # Aplicação principal FastAPI
```

---

## ✅ Pré-requisitos

Antes de rodar o projeto, instale:

* Python **3.10 ou superior**
* **Ollama**
* Git (opcional)

🔗 Instalação do Ollama: [https://ollama.com](https://ollama.com)

---

## 📥 Instalação

Clone o repositório:

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio/backend
```

Crie e ative um ambiente virtual (recomendado):

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\\Scripts\\activate      # Windows
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

### 📌 Gerenciamento de Dependências

* `requirements-dev.txt` → desenvolvimento (versões flexíveis)
* `requirements-prod.txt` → produção (versões fixas)

---

## 🧠 Configuração do Modelo e RAG

### 1️⃣ Criação do Modelo no Ollama

```bash
ollama create bradesco-seguros -f ollama/Modelfile
```

* O modelo é armazenado localmente
* Os pesos **não são versionados** no GitHub

### 2️⃣ Ingestão de Documentos

```bash
python ingest.py
```

* Utiliza `docs/bradesco_seguros_portfolio_rag.txt`
* Cria o banco vetorial em `chroma_db/`

---

## ▶️ Executando o Projeto

```bash
uvicorn main:app --reload
```

Acesse no navegador:

* Aplicação: [http://127.0.0.1:8000](http://127.0.0.1:8000)
* Swagger (API): [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🧪 Testes

Scripts disponíveis:

```bash
python test_fluxo_real.py      # Classificação de perguntas
python test_prompt_builder.py  # Prompt Builder
python test_deps.py            # Dependências e imports
python test_main_logic.py      # Lógica principal
```

---

## 🔁 Exemplos de Uso

### Perguntas Gerais

* "O que é seguro de vida?"
* "Como funciona a previdência privada?"
* "Quais são os produtos da Bradesco Seguros?"

### Perguntas Específicas (RAG)

* "Quanto custa o seguro auto?"
* "Qual o IOF do seguro residencial?"
* "Quais as coberturas do plano de saúde?"

### Teste via API

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Qual o preço do seguro auto?"}'
```

---

## 📱 Acesso pelo Celular (Mesma Rede)

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Acesse:

```
http://SEU_IP_LOCAL:8000
```

---

## 🌐 Execução Online

❗ **Este projeto não funciona online por padrão.**

Motivos:

* O Ollama executa o modelo localmente
* Execução online exigiria infraestrutura com GPU dedicada

Adequado para:

* Estudos
* Provas de conceito
* Portfólio técnico

---

## 🔐 Segurança e Boas Práticas

* Nenhum token de API externa é utilizado
* Nenhum dado sensível é versionado
* Modelo local garante privacidade
* Dependências com versões controladas

---

## 📈 Roadmap Concluído ✅

* ✔️ RAG completo
* ✔️ Classificação automática de perguntas
* ✔️ Query Expansion
* ✔️ Streaming de respostas em tempo real
* ✔️ Arquitetura modular
* ✔️ Testes automatizados
* ✔️ Documentação técnica

---

## 🚀 Próximos Passos

* UX/UI: melhoria da experiência do usuário
* Favicon personalizado
* Dockerização da aplicação
* Sistema de logs mais robusto
* Expansão da base de documentos
* Cache de respostas frequentes
* Suporte a múltiplos modelos Ollama
* Autenticação simples (opcional)

---

## ⚠️ Aviso Legal

Este projeto é **educacional e demonstrativo**.
Não representa um produto oficial da **Bradesco Seguros**.

---

## 👨‍💻 Autor

**Marcos Matioli**
Projeto desenvolvido para estudo de **IA Generativa, LLMs locais, RAG** e aplicações de chat.

---

## 📄 Licença

Este projeto está sob a licença **MIT**.
Consulte o arquivo `LICENSE` para mais detalhes.
