# 🤖 Chat IA – Bradesco Seguros (LLM Local)

Este projeto é uma **prova de conceito de IA generativa** focada em **produtos da Bradesco Seguros**, utilizando um **LLM local via Ollama**, com backend em **FastAPI** e interface de **chat responsiva**, inspirada em aplicativos de mensagem.

O objetivo é demonstrar:

## 🚀 Funcionalidades

* Chat em tempo real com **streaming de respostas token por token**
* Indicador de **“Digitando…”** durante o processamento do modelo
* Interface web responsiva, inspirada em aplicativos de mensagem
* Backend assíncrono com **FastAPI**
* Integração com **LLM local via Ollama**
* Modelo especializado em produtos de seguros

> 💡 Diferencial: este projeto implementa streaming real de tokens, proporcionando uma experiência de chat fluida e natural, semelhante a aplicativos comerciais.

---

## 🧠 Visão Geral da Arquitetura

```
Frontend (Web / Mobile)
        ↓
FastAPI (Python)
        ↓
Ollama (LLM Local)
        ↓
Modelo customizado (bradesco-seguros)
```

📌 **Importante:**

* O modelo roda **localmente** via Ollama
* Os pesos do modelo **não fazem parte do repositório**

---

## 📦 Tecnologias Utilizadas

* **Python 3.10+**
* **FastAPI** – API backend
* **Uvicorn** – servidor ASGI
* **Ollama** – execução local de LLMs
* **HTML / CSS / JS** – interface web (chat responsivo)

---

## ✅ Pré-requisitos

Antes de rodar o projeto, você precisa ter instalado:

* Python 3.10 ou superior
* Ollama

🔗 Instalação do Ollama:
[https://ollama.com](https://ollama.com)

---

## 📥 Instalação do Projeto

Clone o repositório:

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

Crie um ambiente virtual (opcional, mas recomendado):

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\\Scripts\\activate     # Windows
```

Instale as dependências:

```bash
cd backend
pip install -r requirements.txt
```

---

## 🧠 Criação do Modelo no Ollama

Este projeto utiliza um **modelo customizado** criado a partir de um `Modelfile`.

Crie o modelo localmente com:

```bash
ollama create bradesco-seguros -f ollama/Modelfile
```

📌 O modelo será armazenado localmente no Ollama.
📌 **Os pesos NÃO são versionados no GitHub.**

---

## ▶️ Executando o Projeto

Inicie o servidor FastAPI:

```bash
uvicorn app:app --reload
```

Acesse no navegador:

```
http://127.0.0.1:8000
```

Documentação automática da API (Swagger):

```
http://127.0.0.1:8000/docs
```

---

## 🔁 Teste da API (Exemplo)

Requisição via `curl`:

```bash
curl -X POST \
  http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "O que é seguro prestamista?"
  }'
```

---

## 📱 Acesso pelo Celular (Mesma Rede)

Para testar no celular:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

Depois, acesse pelo IP da máquina:

```
http://SEU_IP_LOCAL:8000
```

---

## 🌐 Execução Online

❗ **Este projeto NÃO funciona online por padrão.**

Motivo:

* O Ollama executa o modelo localmente
* Para execução online seria necessária infraestrutura com suporte a GPU

Este comportamento é **intencional** e adequado para:

* Estudos
* Provas de conceito
* Portfólio técnico

---

## 🔐 Segurança e Boas Práticas

* Nenhum token de API externa é utilizado
* Nenhum dado sensível é versionado
* Modelo local garante privacidade

---

## 🚀 Próximos Passos (Roadmap)

* [ ] Ajuste fino com LoRA
* [ ] Persistência de contexto
* [ ] Melhoria do front-end (UX)
* [ ] Dockerização
* [ ] Integração com ofertas mensais

---

## ⚠️ Aviso Legal

Este projeto é **educacional e demonstrativo**.
Não representa um produto oficial da Bradesco Seguros.

---

## 👨‍💻 Autor

**Marcos Matioli**

Projeto desenvolvido para estudo de IA generativa, LLMs locais e aplicações comerciais.