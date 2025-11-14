import os
import pandas as pd
from glob import glob
from urllib.parse import unquote

def load_case_data(folder_path, config, case_name):
    """
    Загружает CSV файлы для кейса и скинов.
    Декодирует имена, объединяет в один DataFrame, вычисляет datetime и месяц.
    """
    # Список всех CSV файлов
    csv_files = glob(os.path.join(folder_path, "*.csv"))
    print(f"Всего CSV в папке: {len(csv_files)}")

    df_list = []

    for file in csv_files:
        decoded_name = unquote(os.path.splitext(os.path.basename(file))[0])
        case_items = config['cases'][case_name]

        # Проверка: файл относится к кейсу или его скинам
        if decoded_name == case_name or any(skin in decoded_name for skin in case_items):
            temp_df = pd.read_csv(file)

            # Переименуем столбец с пробелом, если нужно
            if 'unix timestamp' in temp_df.columns:
                temp_df.rename(columns={'unix timestamp': 'unix_timestamp'}, inplace=True)

            # Добавляем новые колонки
            temp_df['source_file'] = os.path.basename(file)
            temp_df['decoded_name'] = decoded_name
            temp_df['datetime'] = pd.to_datetime(temp_df['unix_timestamp'], unit='s')
            temp_df['month'] = temp_df['datetime'].dt.to_period('M')

            df_list.append(temp_df)
            print(f"✅ Загружен: {decoded_name}, строк: {len(temp_df)}")

    if not df_list:
        print(f"⚠️ Для кейса {case_name} не найдено ни одного CSV")
        return pd.DataFrame()

    df = pd.concat(df_list, ignore_index=True)
    print(f"✅ Объединённый DataFrame: {len(df)} строк")
    return df
