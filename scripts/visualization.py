import matplotlib.pyplot as plt

def plot_prices(df_corr, case_name, corr):
    """
    Строит столбчатый график средней цены кейса и всех скинов по месяцам.
    Безопасно работает, если DataFrame пустой.
    """
    if df_corr.empty:
        print(f"⚠️ Нет данных для построения графика: {case_name}")
        return None

    fig, ax = plt.subplots(figsize=(12,6))
    df_corr.plot(kind='bar', ax=ax)
    ax.set_title(f"{case_name} - корреляция кейса и скинов: {corr:.3f}")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Средняя цена")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()
    return fig
