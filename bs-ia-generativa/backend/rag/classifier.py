def classify_question(question: str) -> str:
    specific_keywords = [
        "quanto custa", "preço", "valor", "tabela", "estimado",
        "IOF", "imposto", "custo", "carência", "franquia",
        "percentual", "taxa", "cobertura", "assistência",
        "rede", "vigência", "parcela", "mensalidade", "r$", "ofertas",
        "promoção","mês","promoção do mês",
    ]
    
    question_lower = question.lower()
    
    # DEBUG: Mostra qual palavra-chave foi encontrada
    for keyword in specific_keywords:
        if keyword in question_lower:
            print(f"   Palavra-chave encontrada: '{keyword}'") #mudar para logging se necessário
            return "specific"
    
    return "general"