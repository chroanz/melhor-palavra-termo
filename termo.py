import collections # Importa a biblioteca para contar letras

def encontrar_melhores_palavras_iniciais(lista_palavras):
    # Define pesos para as letras comuns (A, E, I, O, R, S, T)
    letras_comuns_pesos = {
        'A': 2, 'E': 2, 'I': 2, 'O': 2, # Vogais (peso 2)
        'R': 1, 'S': 1, 'T': 1          # Consoantes (peso 1)
    }

    scores = {} # Dicionário para guardar a pontuação de cada palavra

    for palavra in lista_palavras: # Itera sobre cada palavra da lista
        palavra_norm = palavra.upper().strip() # Normaliza a palavra
        
        if len(palavra_norm) != 5: # Ignora palavras que não tenham 5 letras
            continue
            
        score_atual = 0 # Zera o score para a nova palavra
        
        # Conta a frequência de cada letra (ex: 'TESTE' -> {'T':2, 'E':2, 'S':1})
        contagem_letras = collections.Counter(palavra_norm)
        
        tem_repetida = False # Flag para checar repetição
        
        for letra, contagem in contagem_letras.items(): # Itera sobre as letras únicas
            
            if letra in letras_comuns_pesos: # Adiciona pontos se a letra for comum
                score_atual += letras_comuns_pesos[letra]
            
            if contagem > 1: # Penaliza se a letra aparecer mais de uma vez
                score_atual -= 3 # Penalidade por repetição
                tem_repetida = True
        
        if not tem_repetida: # Dá um bônus se a palavra usar 5 letras únicas
            score_atual += 2
            
        scores[palavra] = score_atual # Salva o score final da palavra

    # Ordena o dicionário de scores, do maior para o menor
    palavras_ordenadas = sorted(scores.items(), key=lambda item: item[1], reverse=True)

    return palavras_ordenadas[:5] # Retorna apenas os 5 primeiros

palavras_demo = [
    "SERIA", "AREIA", "CASAS", "TERMO", "POUCO", "RAIOS", "LENTO", 
    "CULTO", "CARRO", "AERIO", "AUDIO", "RADIO", "TESTE", "SACRO", "UREIA"
]

top_5 = encontrar_melhores_palavras_iniciais(palavras_demo)

print("Top 5 Palavras (Estratégia Intuitiva):")
for i, (palavra, score) in enumerate(top_5):
    print(f"{i+1}. {palavra} (Score: {score})")