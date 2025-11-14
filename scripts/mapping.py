import os
from glob import glob
from urllib.parse import unquote
import yaml
from rapidfuzz import fuzz

def load_config(path="config/cases.yaml"):
    """Загрузка словаря кейсов из YAML"""
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def map_cases_to_existing_files(folder_path, config, threshold=85):
    """
    Сопоставляет кейсы и скины из словаря с реально существующими CSV-файлами.
    Возвращает словарь: case -> list существующих скинов.
    """
    csv_files = glob(os.path.join(folder_path, "*.csv"))
    decoded_files = [unquote(os.path.basename(f)) for f in csv_files]

    matched_cases = {}
    for case_name, skins in config['cases'].items():
        matched_skins = []
        # ищем кейс
        for df_name in decoded_files:
            score = fuzz.partial_ratio(case_name.lower(), df_name.lower())
            if score >= threshold:
                matched_skins.append(case_name)  # добавляем сам кейс
                break
        # ищем скины
        for skin in skins:
            for df_name in decoded_files:
                score = fuzz.partial_ratio(skin.lower(), df_name.lower())
                if score >= threshold:
                    matched_skins.append(skin)
                    break
        if matched_skins:
            matched_cases[case_name] = matched_skins
    return matched_cases
