def build_rag_prompt(question: str, context: str) -> str:
    """Prompt quando temos contexto do RAG"""
    return f"""
Você é um assistente da Bradesco Seguros com acesso a informações atualizadas.

INFORMAÇÕES ATUALIZADAS (CONTEXTO):
{context}

REGRAS IMPORTANTES:
1. Para valores, preços, números, coberturas específicas, datas ou detalhes técnicos, use APENAS as informações do CONTEXTO
2. Se algo não estiver no CONTEXTO, você pode complementar com seu conhecimento geral sobre produtos Bradesco
3. Seja claro sobre a fonte da informação: quando usar dados do contexto, indique isso implicitamente

PERGUNTA:
{question}
"""


def build_general_prompt(question: str) -> str:
    """Prompt para perguntas gerais (sem RAG) - APENAS UMA VEZ!"""
    return f"""
Você é um assistente especializado nos produtos da Bradesco Seguros.
Use seu conhecimento geral para responder à pergunta de forma clara e objetiva.

PERGUNTA:
{question}
"""
