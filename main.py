import os
from scripts.etl import load_case_data
from scripts.analysis import correlation_case_vs_skins
from scripts.visualization import plot_prices
from scripts.mapping import load_config

def main():
    # Путь к папке с CSV
    folder_path = os.path.join("data", "raw")
    
    # Загружаем словарь кейсов
    config = load_config("cases.yaml")

    # Обрабатываем каждый кейс из словаря
    for case_name in config['cases'].keys():
        print(f"\n🔹 Обрабатываем кейс: {case_name}")

        # Загружаем данные по кейсу и скинам через ETL
        df = load_case_data(folder_path, config, case_name)

        if df.empty:
            print(f"⚠️ Пропускаем кейс {case_name} — нет данных после загрузки")
            continue

        # Рассчитываем корреляцию между ценой кейса и всех скинов
        df_corr, corr = correlation_case_vs_skins(df, case_name, config)

        if df_corr.empty or corr is None:
            print(f"⚠️ Пропускаем кейс {case_name} — нет данных для анализа")
            continue

        fig = plot_prices(df_corr, case_name, corr)

if __name__ == "__main__":
    main()
