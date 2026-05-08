import os
import concurrent.futures 
from scraper.api import get_followers, get_following
from processing.data_processor import process_follower
from output.exporter import save_to_excel
from output.visualizer import draw_detailed_graph

def main():
    target_profile = input("Qual o @ do perfil que você quer analisar? (ex: hyd_events) ")
    os.makedirs("doc", exist_ok=True)
    output_file = os.path.join("doc", f"{target_profile}_instagram_data.xlsx")
    MAX_WORKERS = 5

    print(f"Alvo: {target_profile} | Buscando TODOS os seguidores e seguindo.")
    
    followers_list = get_followers(target_profile)
    if not followers_list:
        print("Não foi possível obter a lista de seguidores.")
        return
    
    following_list = get_following(target_profile)
    if not following_list:
        print("Não foi possível obter a lista de 'seguindo'.")
        return

    total = len(followers_list)
    print(f"\nLista de {total} seguidores obtida. Iniciando extração...")

    tasks = [(idx, follower, total) for idx, follower in enumerate(followers_list, 1)]
    results = []
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        for r in executor.map(process_follower, tasks):
            if r is not None:
                results.append(r)

    if results:
        save_to_excel(results, output_file)
        draw_detailed_graph(target_profile, followers_list, following_list)
    else:
        print("Nenhum dado foi coletado.")

if __name__ == "__main__":
    main()