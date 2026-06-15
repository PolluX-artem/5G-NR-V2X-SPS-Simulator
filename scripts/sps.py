# Реализация механизма полупостоянного планирования SPS для сети 5G NR-V2X.

import numpy as np


def allocate_resource(
        resource_pool,
        vehicle,
        current_time,
        sps_period
):
    # Поиск свободного ресурса и его резервирование
    # Возвращает: информацию о результате передачи

    vehicle_id = vehicle["id"]

    # если ресурс уже выбран

    if vehicle["reserved_resource"] is not None:
        resource = vehicle["reserved_resource"]

        return reserve_existing_resource(
            resource_pool,
            vehicle_id,
            resource,
            current_time,
            sps_period
        )

    number_of_resources = resource_pool.shape[1]


    # список ресурсов

    resources = list(
        range(number_of_resources)
    )

    # перемешиваем порядок проверки

    np.random.shuffle(
        resources
    )

    selected_resource = None

    # проверяем каждый ресурс

    for resource in resources:
        free = True
        # проверяем период SPS
        for time in range(
                current_time,
                min(
                    current_time + sps_period,
                    resource_pool.shape[0]
                )
        ):
            if resource_pool[time][resource] == 1:
                free = False
                break

        # нали свободный ресурc
        if free:
            selected_resource = resource
            break

    # если свободных ресурсов нет

    if selected_resource is None:
        return {
            "vehicle": vehicle_id,
            "resource": -1,
            "status": "COLLISION"
        }

    # сохраняем ресурс SPS
    vehicle["reserved_resource"] = selected_resource

    # резервируем ресурс
    for time in range(
            current_time,
            min(
                current_time + sps_period,
                resource_pool.shape[0]
            )
    ):
        resource_pool[time][selected_resource] = vehicle_id

    return {
        "vehicle": vehicle_id,
        "resource": selected_resource,
        "status": "OK"

    }

def reserve_existing_resource(
        resource_pool,
        vehicle_id,
        resource,
        current_time,
        sps_period
):
    # Повторное использование ранее выбранного ресурса

    for time in range(
            current_time,
            min(
                current_time + sps_period,
                resource_pool.shape[0]
            )
    ):
        if (
                resource_pool[time][resource] != 0
                and resource_pool[time][resource] != vehicle_id
        ):
            return {
                "vehicle": vehicle_id,
                "resource": resource,
                "status": "COLLISION"
            }

    for time in range(
            current_time,
            min(
                current_time + sps_period,
                resource_pool.shape[0]
            )
    ):
        resource_pool[time][resource] = vehicle_id


    return {
        "vehicle": vehicle_id,
        "resource": resource,
        "status": "OK"
    }
