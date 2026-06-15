
# --------- Модуль симуляции сети 5G NR-V2X --------------

import numpy as np
from scripts.sps import allocate_resource


def create_vehicles(
        number_of_vehicles,
        cam_period=10
):

    # Создание списка автомобилей

    # cam_period: период отправки CAM в слотах

    vehicles = []

    for i in range(number_of_vehicles):
        vehicles.append(
            {
                "id": i,
                "cam_period": cam_period,
                "next_cam_time": 0,
                "reserved_resource": None
            }
        )

    return vehicles

def generate_message(
        vehicle,
        time,
        denm_probability
):

    # Определение типа сообщения
    # Возвращает: CAM, DENM, None

    # сначала проверяем CAM
    if time >= vehicle["next_cam_time"]:
        vehicle["next_cam_time"] += vehicle["cam_period"]
        return "CAM"

    # затем случайный DENM
    if np.random.random() < denm_probability:
        return "DENM"

    return None

def run_simulation(
        vehicles,
        time_slots,
        resource_blocks,
        sps_period,
        denm_probability
):

    # Основной цикл симуляции

    # матрица ресурсов
    resource_pool = np.zeros(
        (
            time_slots,
            resource_blocks
        ),
        dtype=int
    )

    log = []

    for time in range(time_slots):
        for vehicle in vehicles:
            message = generate_message(
                vehicle,
                time,
                denm_probability
            )

            # нет сообщения
            # ничего не делаем
            if message is None:
                continue

            result = allocate_resource(
                resource_pool,
                vehicle,
                time,
                sps_period
            )
            success = (
                result["status"] == "OK"
            )

            log.append(
                {
                    "time": time,
                    "vehicle": vehicle["id"],
                    "message": message,
                    "resource": result["resource"],
                    "status": result["status"],
                    "delay": (
                        2 if success
                        else 10
                    ),
                    "success": success
                }
            )

    return log, resource_pool
