# Графический интерфейс для симуляции 5G NR-V2X SPS

import tkinter as tk
from tkinter import messagebox

from scripts.simulator import (
    create_vehicles,
    run_simulation
)

from scripts.report import (
    create_dataframe,
    calculate_statistics,
    save_log,
    save_report
)

from scripts.plots import (
    plot_resource_pool,
    plot_delay_histogram,
    plot_transmission_statistics
)


def start_simulation():
    # Запуск симуляции после нажатия кнопки

    try:
        vehicles_number = int(
            vehicles_entry.get()
        )
        time_slots = int(
            time_entry.get()
        )
        resources = int(
            resources_entry.get()
        )
        sps_period = int(
            sps_entry.get()
        )
        denm_probability = float(
            denm_entry.get()
        )
        cam_period = int(
            cam_entry.get()
        )
        vehicles = create_vehicles(
            vehicles_number,
            cam_period
        )
        log, resource_pool = run_simulation(
            vehicles,
            time_slots,
            resources,
            sps_period,
            denm_probability
        )
        df = create_dataframe(log)
        statistics = calculate_statistics(df)

        save_log(
            df,
            "Data/simulation_log.csv"
        )
        save_report(
            statistics,
            "Output/report.txt"
        )
        plot_resource_pool(
            resource_pool,
            "Graphics/resource_pool.png"
        )
        plot_delay_histogram(
            df,
            "Graphics/delay.png"
        )
        plot_transmission_statistics(
            df,
            "Graphics/success.png"
        )
        messagebox.showinfo(
            "Готово",
            "Симуляция завершена"
        )

    except Exception as error:
        messagebox.showerror(
            "Ошибка",
            str(error)
        )

window = tk.Tk()

window.title(
    "Симулятор 5G NR-V2X SPS"
)

window.geometry(
    "400x400"
)

tk.Label(
    window,
    text="Количество автомобилей"
).pack()  # выравнивание
vehicles_entry = tk.Entry(window)
vehicles_entry.insert(  # значение по умолчанию
    0,
    "50"
)
vehicles_entry.pack()

tk.Label(
    window,
    text="Количество временных слотов"
).pack()
time_entry = tk.Entry(window)
time_entry.insert(
    0,
    "100"
)
time_entry.pack()

tk.Label(
    window,
    text="Количество ресурсов"
).pack()
resources_entry = tk.Entry(window)
resources_entry.insert(
    0,
    "20"
)
resources_entry.pack()

tk.Label(
    window,
    text="Период SPS"
).pack()
sps_entry = tk.Entry(window)
sps_entry.insert(
    0,
    "5"
)
sps_entry.pack()

tk.Label(
    window,
    text="Период CAM"
).pack()
cam_entry = tk.Entry(window)
cam_entry.insert(
    0,
    "10"
)
cam_entry.pack()

tk.Label(
    window,
    text="Вероятность DENM"
).pack()
denm_entry = tk.Entry(window)
denm_entry.insert(
    0,
    "0.01"
)
denm_entry.pack()

button = tk.Button(
    window,
    text="Запустить симуляцию",
    command=start_simulation
)

button.pack(
    pady=20
)
