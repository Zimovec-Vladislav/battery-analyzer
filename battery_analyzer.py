"""
Модуль для анализа состояния батареи дрона.
Используется для определения критических ситуаций во время полета.
"""

# Константы (можно вынести в отдельный config.py, но для простоты оставим здесь)
CRITICAL_VOLTAGE = 3.3  # Вольт на банку - критический уровень
WARNING_VOLTAGE = 3.5  # Вольт на банку - предупреждение
CELLS_COUNT = 4  # Количество банок в батарее (4S - стандарт для FPV)


def analyze_battery_voltage(voltage_readings: list[float]) -> dict:
    """
    Анализирует список показаний напряжения батареи и возвращает статус.

    Args:
        voltage_readings: Список измерений напряжения (в вольтах на банку)

    Returns:
        dict с ключами:
        - status: 'critical', 'warning', или 'normal'
        - min_voltage: минимальное напряжение из списка
        - avg_voltage: среднее напряжение
        - critical_count: количество замеров ниже критического уровня

    Example:
        >>> readings = [3.8, 3.7, 3.6, 3.5, 3.4, 3.3, 3.2]
        >>> result = analyze_battery_voltage(readings)
        >>> result['status']
        'critical'
    """
    if not voltage_readings:
        raise ValueError("Список показаний не может быть пустым")

    min_voltage = min(voltage_readings)
    avg_voltage = sum(voltage_readings) / len(voltage_readings)
    critical_count = sum(1 for v in voltage_readings if v < CRITICAL_VOLTAGE)

    # Определяем статус
    if min_voltage < CRITICAL_VOLTAGE:
        status = "critical"
    elif min_voltage < WARNING_VOLTAGE:
        status = "warning"
    else:
        status = "normal"

    return {
        "status": status,
        "min_voltage": min_voltage,
        "avg_voltage": round(avg_voltage, 3),
        "critical_count": critical_count
    }


def should_trigger_rtl(voltage_readings: list[float], consecutive_critical: int = 3) -> bool:
    """
    Определяет, нужно ли включать режим возврата домой (RTL).

    RTL срабатывает, если последние N замеров подряд ниже критического уровня.
    Это защищает от ложных срабатываний при кратковременных просадках.

    Args:
        voltage_readings: Список измерений напряжения (последние N значений)
        consecutive_critical: Сколько подряд критических замеров нужно для RTL

    Returns:
        True если нужно включать RTL, False если нет
    """
    if len(voltage_readings) < consecutive_critical:
        return False

    # Проверяем последние N значений
    last_readings = voltage_readings[-consecutive_critical:]
    return all(v < CRITICAL_VOLTAGE for v in last_readings)


# Для быстрого тестирования вручную
if __name__ == "__main__":
    # Пример нормального полета
    normal_flight = [3.9, 3.85, 3.8, 3.75, 3.7]
    result = analyze_battery_voltage(normal_flight)
    print(f"Нормальный полет: {result}")

    # Пример критической ситуации
    critical_flight = [3.8, 3.6, 3.4, 3.3, 3.2, 3.1, 3.0]
    result = analyze_battery_voltage(critical_flight)
    print(f"Критический полет: {result}")

    # Проверка RTL
    print(f"Нужен RTL? {should_trigger_rtl(critical_flight)}")