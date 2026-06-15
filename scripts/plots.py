
# Построение графиков результатов симуляции 5G NR-V2X

import matplotlib.pyplot as plt

def plot_resource_pool(
        resource_pool,
        filename="resource_pool.png"
):

    # Отображение распределения ресурсов SPS
    plt.figure(
        figsize=(10, 6)
    )

    plt.imshow(
        resource_pool,
        aspect="auto",
        interpolation="nearest"
    )

    plt.colorbar(
        label="ID транспорта"
    )
    plt.xlabel(
        "Ресурс"
    )
    plt.ylabel(
        "Временной слот"
    )
    plt.title(
        "Распределение ресурсов SPS"
    )
    plt.savefig(
        filename,
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()


def plot_delay_histogram(
        df,
        filename
):

    # Гистограмма задержек

    plt.figure(
        figsize=(8, 5)
    )
    plt.hist(
        df["delay"],
        bins=20
    )
    plt.xlabel(
        "Задержка (мс)"
    )
    plt.ylabel(
        "Количество сообщений"
    )
    plt.title(
        "Распределение задержки сообщений"
    )
    plt.savefig(
        filename,
        bbox_inches="tight"
    )

    plt.close()


def plot_transmission_statistics(
        df,
        filename
):

    # График успешных и неуспешных передач.

    success_count = (
        df["success"]
        .value_counts()    # количество каждого из значений
    )
    labels = [
        "Успешные передачи",
        "Коллизии"
    ]
    values = [
        success_count.get(True, 0),  # второй аргумент - дефолтное значение
        success_count.get(False, 0)
    ]

    plt.figure(
        figsize=(6, 4)
    )
    plt.bar(
        labels,
        values
    )
    plt.ylabel(
        "Количество сообщений"
    )
    plt.title(
        "Статистика успешности передач"
    )
    plt.savefig(
        filename,
        bbox_inches="tight"
    )

    plt.close()
