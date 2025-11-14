import pandas as pd

def correlation_case_vs_skins(df, case_name, config):
    """
    Рассчитывает корреляцию цены кейса и всех скинов по месяцам.
    Работает напрямую с DataFrame после etl.py.
    """

    if df.empty:
        print(f"⚠️ DataFrame пустой, кейс {case_name} пропущен")
        return pd.DataFrame(), None

    # --- фильтрация кейса ---
    case_df = df[df['decoded_name'].str.contains(case_name, case=False, regex=False)].copy()

    # --- фильтрация скинов ---
    skins_list = config['cases'][case_name]
    skins_df = df[
        df['decoded_name'].apply(lambda x: any(skin in x for skin in skins_list)) &
        (~df['decoded_name'].str.contains(case_name, case=False, regex=False))
    ].copy()

    # проверяем наличие данных
    if case_df.empty or skins_df.empty:
        print(f"⚠️ Нет данных для кейса {case_name} или скинов после фильтрации")
        return pd.DataFrame(), None

    # --- агрегируем по месяцу ---
    case_monthly = case_df.groupby('month')['price'].mean()
    skins_monthly = skins_df.groupby('month')['price'].mean()

    # --- объединяем в один DataFrame для корреляции ---
    df_corr = pd.concat([case_monthly, skins_monthly], axis=1)
    df_corr.columns = ['case_price', 'skins_price']

    # --- вычисляем корреляцию ---
    corr = df_corr['case_price'].corr(df_corr['skins_price'])
    return df_corr, corr
