"""
Тесты для модуля battery_analyzer.
Запускаются командой: pytest test_battery.py -v
"""

import pytest
from battery_analyzer import analyze_battery_voltage, should_trigger_rtl, CRITICAL_VOLTAGE


class TestAnalyzeBatteryVoltage:
    """Тесты функции analyze_battery_voltage"""

    def test_normal_flight(self):
        """Тест нормального полета - напряжение выше warning"""
        readings = [3.9, 3.85, 3.8, 3.75, 3.7]
        result = analyze_battery_voltage(readings)

        assert result["status"] == "normal"
        assert result["min_voltage"] == 3.7
        assert result["critical_count"] == 0

    def test_warning_flight(self):
        """Тест полета с предупреждением - напряжение между warning и critical"""
        readings = [3.8, 3.7, 3.6, 3.5, 3.45]
        result = analyze_battery_voltage(readings)

        assert result["status"] == "warning"
        assert result["min_voltage"] == 3.45
        assert result["critical_count"] == 0

    def test_critical_flight(self):
        """Тест критического полета - напряжение ниже critical"""
        readings = [3.8, 3.6, 3.4, 3.3, 3.2, 3.1, 3.0]
        result = analyze_battery_voltage(readings)

        assert result["status"] == "critical"
        assert result["min_voltage"] == 3.1
        assert result["critical_count"] == 3  # 3.2, 3.1, и 3.0 (если бы было)

    def test_empty_readings_raises_error(self):
        """Тест: пустой список должен вызывать ошибку"""
        with pytest.raises(ValueError, match="Список показаний не может быть пустым"):
            analyze_battery_voltage([])

    def test_single_critical_reading(self):
        """Тест: одно критическое показание"""
        readings = [3.2]
        result = analyze_battery_voltage(readings)

        assert result["status"] == "critical"
        assert result["min_voltage"] == 3.2
        assert result["critical_count"] == 1


class TestShouldTriggerRTL:
    """Тесты функции should_trigger_rtl"""

    def test_rtl_triggered_after_consecutive_critical(self):
        """Тест: RTL срабатывает после 3 подряд критических замеров"""
        readings = [3.8, 3.6, 3.4, 3.2, 3.1, 3.0]  # Последние 3 ниже 3.3
        assert should_trigger_rtl(readings) is True

    def test_rtl_not_triggered_on_short_glitch(self):
        """Тест: RTL не срабатывает при кратковременной просадке"""
        readings = [3.8, 3.7, 3.6, 3.2, 3.5, 3.4]  # Только одно критическое
        assert should_trigger_rtl(readings) is False

    def test_rtl_not_triggered_with_insufficient_data(self):
        """Тест: RTL не срабатывает, если данных меньше, чем нужно"""
        readings = [3.2, 3.1]  # Только 2 замера, нужно 3
        assert should_trigger_rtl(readings, consecutive_critical=3) is False

    def test_rtl_custom_threshold(self):
        """Тест: RTL с настраиваемым порогом"""
        readings = [3.8, 3.6, 3.4, 3.2, 3.1]  # Последние 2 ниже 3.3
        assert should_trigger_rtl(readings, consecutive_critical=2) is True


# Дополнительные тесты для граничных случаев
def test_exact_critical_voltage():
    """Тест: напряжение ровно на границе critical"""
    readings = [3.3]
    result = analyze_battery_voltage(readings)

    # 3.3 НЕ меньше 3.3, поэтому это warning, а не critical
    assert result["status"] == "warning"
    assert result["critical_count"] == 0


def test_just_below_critical():
    """Тест: напряжение чуть ниже critical"""
    readings = [3.29]
    result = analyze_battery_voltage(readings)

    assert result["status"] == "critical"
    assert result["critical_count"] == 1