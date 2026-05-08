import networkx as nx
import matplotlib.pyplot as plt
import matplotlib as mpl
import math
import os

def organizar_em_pilhas(lista_pessoas, x_inicio_grupo, y_passo, pilhas_por_grupo):
    qtd_pessoas = len(lista_pessoas)
    posicoes_grupo = {}
    if qtd_pessoas == 0:
        return posicoes_grupo

    x_coluna_dist = 6
    pessoas_por_pilha = math.ceil(qtd_pessoas / pilhas_por_grupo) 
    if pessoas_por_pilha == 0:
        return posicoes_grupo
        
    for i, pessoa in enumerate(lista_pessoas):
        idx_pilha = i // pessoas_por_pilha 
        idx_na_pilha = i % pessoas_por_pilha 
        x = x_inicio_grupo + (idx_pilha * x_coluna_dist) 
        y_total_pilha = min(pessoas_por_pilha, qtd_pessoas - (idx_pilha * pessoas_por_pilha))
        y_start_pilha = (y_total_pilha - 1) * y_passo / 2
        y = y_start_pilha - idx_na_pilha * y_passo
        posicoes_grupo[pessoa] = (x, y)
        
    return posicoes_grupo

def draw_detailed_graph(target, followers_list, following_list):
    print("\nIniciando geração do grafo detalhado...")
    followers_set = {f.get("username") for f in followers_list if f.get("username")}
    following_set = {f.get("username") for f in following_list if f.get("username")}

    mutuais = list(following_set.intersection(followers_set))
    so_seguindo = list(following_set - followers_set)
    so_seguidores = list(followers_set - following_set)

    G = nx.DiGraph()
    G.add_node(target) 

    for pessoa in mutuais:
        G.add_edges_from([(target, pessoa), (pessoa, target)])
    for pessoa in so_seguindo:
        G.add_edge(target, pessoa)
    for pessoa in so_seguidores:
        G.add_edge(pessoa, target)

    pos = {target: (0, 0)}
    y_passo, pilhas_por_grupo = 1.5, 3

    pos.update(organizar_em_pilhas(so_seguidores, -30, y_passo, pilhas_por_grupo)) 
    pos.update(organizar_em_pilhas(mutuais, -15, y_passo, pilhas_por_grupo)) 
    pos.update(organizar_em_pilhas(so_seguindo, 15, y_passo, pilhas_por_grupo)) 

    cores = ["gold" if n == target else "limegreen" if n in mutuais else "skyblue" if n in so_seguindo else "lightcoral" for n in G.nodes()]

    try:
        mpl.rcParams['font.family'] = 'Comic Sans MS'
    except:
        mpl.rcParams['font.family'] = 'sans-serif'

    plt.figure(figsize=(25, 18)) 
    nx.draw(G, pos, with_labels=True, node_color=cores, node_size=1000, font_size=8, arrows=True, arrowsize=10, font_weight="bold", edge_color='gray', alpha=0.8)

    plt.title(f"Grafo Detalhado de Relacionamentos de @{target}", fontsize=18)
    plt.axis('off') 
    
    os.makedirs("img", exist_ok=True) 
    graph_filename = os.path.join("img", f"{target}_detailed_graph.png")
    plt.savefig(graph_filename)
    print(f"✅ Grafo salvo como {graph_filename}")