pedidos = [
    {
        "cliente": "Ana",
        "itens": [
            {"prato": "lasanha", "preço": 30},
            {"prato": "Suco de Laranja", "preço": 8}
        ]
    },
    {
        "cliente": "Bruno",
        "itens": [
            {"prato": "Pizza", "preço": 40},
            {"prato": "Refrigerante", "preço": 6},
            {"prato": "Sobremesa", "preço": 12}
        ]
    },
    {
        "cliente": "Carla",
        "itens": [
            {"prato": "Pizza", "preço": 40},
            {"prato": "Suco de Laranja", "preço": 8}

        ]
    }
]

def total_gasto(nome_cliente):
    total = 0
    for pedido in pedidos:
        if pedido["cliente"] == nome_cliente:
            for item in pedido["itens"]:
                total += item["preço"]
    return total 

print (total_gasto("Ana"))
print (total_gasto("Bruno"))
print (total_gasto("Carla"))

atletas = [
    {
        "nome": "Lucas",
        "idade": 20,
        "modalidades": ["Natação", "Corrida"],
        "treinos": {"Natação": 12, "Corrida": 8}
    },
    {
        "nome": "Mariana",
        "idade": 25,
        "modalidades": ["Musculação", "Yoga", "Pilates"],
        "treinos": {"Musculação": 15, "Yoga": 10, "Pilates": 5}
    },
    {
        "nome": "João",
        "idade": 22,
        "modalidades": ["Corrida", "Ciclismo"],
        "treinos": {"Corrida": 20, "Ciclismo": 18}
    }
]

def desempenho_atletas(atletas, esporte):
    idades = [a["idade"] for a in atletas if esporte in a["modalidades"]]
    media_idade = sum(idades) / len(idades) if idades else 0
    mais_treinos = {a["nome"]: max(a["treinos"], key=a["treinos"].get) for a in atletas}
    multi = [a["nome"] for a in atletas if len(a["modalidades"]) > 2]
    return media_idade, mais_treinos, multi

media, mais_treinos, multi = desempenho_atletas(atletas, "Corrida")

print("Média de idade (Corrida):", media)
print("Esporte mais treinado de cada atleta:", mais_treinos)
print("Atletas com mais de 2 modalidades:", multi)

musicas = [
    {
        "titulo": "When i Come Around",
        "artista": "Green Day",
        "downloads": 6800,
        "avaliacoes": [5, 4, 5, 5, 4, 5]

    },
    {
        "titulo": "Good Times Bad Times",
        "artista": "Led Zeppelin",
        "downloads": 8900,
        "avaliacoes": [5, 5, 5, 4, 4, 5]
    },
    {
        "titulo": "Brown Sugar",
        "artista": "Rolling Stones",
        "downloads": 9000,
        "avaliacoes": [5, 5, 4, 5, 5, 5]
    }
]

def media_avaliacao(musica):
    notas = musica ["avaliacoes"]
    if len(notas) == 0:
        return 0
    media = sum(notas) / len(notas)
    return media

print(media_avaliacao("Green Day"))
print(media_avaliacao("Led Zeppelin"))
print(media_avaliacao("Rolling Stones"))

filmes = [
    {
        "titulo": "The Godfather",
        "diretor": "Francis Ford Coppola",
        "bilheteria": 830,
        "avaliacoes": [9, 10, 8, 9, 10]
    },
    {
        "titulo": "Goodfellas",
        "diretor": "Martin Scorsese",
        "bilheteria": 2797,
        "avaliacoes": [9, 9, 10, 10, 9]
    },
    {
        "titulo": "Taxi Driver",
        "diretor": "Martin Scorsese",
        "bilheteria": 1005,
        "avaliacoes": [10, 10, 9, 10, 10]
    },
    {
        "titulo": "Club Fight",
        "diretor": "David Fincher",
        "bilheteria": 1029,
        "avaliacoes": [8, 9, 9, 8, 9]
    }
]


def top_bilheteria(filmes):
    return sorted(filmes, key=lambda x: x['bilheteria'], reverse=True)[:3]

def top_avaliacao(filmes):
    return sorted(filmes, key=lambda x: sum(x['avaliacoes'])/len(x['avaliacoes']), reverse=True)[:3]

def bilheteria_por_diretor(filmes):
    resultado = {}
    for filme in filmes:
        diretor = filme['diretor']
        resultado[diretor] = resultado.get(diretor, 0) + filme['bilheteria']
    return resultado

def campeao(filmes):
    return max(filmes, key=lambda x: x['bilheteria'] + sum(x['avaliacoes'])/len(x['avaliacoes']))


print("Top 3 bilheteria:", top_bilheteria(filmes))
print("Top 3 avaliação:", top_avaliacao(filmes))
print("Bilheteria por diretor:", bilheteria_por_diretor(filmes))
print("Campeão absoluto:", campeao(filmes))