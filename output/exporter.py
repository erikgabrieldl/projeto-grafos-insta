import pandas as pd

def save_to_excel(data, filename):
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"\n✅ Dados salvos com sucesso em {filename} ({len(data)} perfis)")