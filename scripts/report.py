
# Формирование статистики и отчётов для модели 5G NR-V2X

import pandas as pd


def create_dataframe(log):

    # Преобразование журнала симуляции в DataFrame
    # Параметр: log: список событий
    # Возвращает: DataFrame

    df = pd.DataFrame(log)
    return df

def save_log(df, filename):

    # Сохранение журнала в CSV

    df.to_csv(
        filename,
        index=False  # убираем индекс pandas
    )


def calculate_statistics(df):
    # Расчёт основных характеристик сети
    # Возвращает: словарь статистики

    total_messages = len(df)
    successful_messages = df["success"].sum()

    reliability = (
        successful_messages /
        total_messages
    )

    average_delay = df["delay"].mean()

    collisions = (
        df["success"] == False
    ).sum()

    statistics = {
        "total_messages": total_messages,
        "successful_messages": successful_messages,
        "collisions": collisions,
        "reliability": reliability,
        "average_delay": average_delay
    }

    return statistics


def save_report(statistics, filename):
    # Создание текстового отчёта

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:
        file.write(
            "Отчёт симуляции 5G NR-V2X\n"
        )
        file.write(
            "--------------------------\n\n"
        )
        file.write(
            f"Всего сообщений: "
            f"{statistics['total_messages']}\n"
        )
        file.write(
            f"Успешные передачи: "
            f"{statistics['successful_messages']}\n"
        )
        file.write(
            f"Коллизии: "
            f"{statistics['collisions']}\n"
        )
        file.write(
            f"Надёжность: "
            f"{statistics['reliability']*100:.2f}%\n"
        )
        file.write(
            f"Средняя задержка: "
            f"{statistics['average_delay']:.2f} мс\n"
        )
