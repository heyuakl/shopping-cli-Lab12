
import pytest

from shoppingcli.decorators import count_calls, log_calls, retry


def test_count_calls():
    """Проверяет подсчёт количества вызовов."""

    @count_calls
    def example():
        return 10

    example()
    example()

    assert example.call_count == 2


def test_independent_counters():
    """Проверяет независимость счётчиков."""

    @count_calls
    def first():
        pass

    @count_calls
    def second():
        pass

    first()
    first()
    second()

    assert first.call_count == 2
    assert second.call_count == 1


def test_log_calls(caplog):
    """Проверяет запись вызова функции в лог."""

    @log_calls
    def example():
        return 10

    with caplog.at_level("DEBUG", logger="shoppingcli"):
        result = example()

    assert result == 10
    assert "Вызов example" in caplog.text
    assert "Результат функции example" in caplog.text


def test_retry_success():
    """Проверяет повторный вызов после ошибки."""

    attempts = []

    @retry(times=3)
    def example():
        attempts.append(1)

        if len(attempts) < 3:
            raise ValueError("Ошибка")

        return "Успех"

    result = example()

    assert result == "Успех"
    assert len(attempts) == 3


def test_retry_raises_exception():
    """Проверяет ошибку после всех неудачных попыток."""

    attempts = []

    @retry(times=3)
    def example():
        attempts.append(1)
        raise ValueError("Ошибка")

    with pytest.raises(ValueError, match="Ошибка"):
        example()

    assert len(attempts) == 3


def test_retry_invalid_times():
    """Проверяет запрет нулевого количества попыток."""

    with pytest.raises(ValueError):
        retry(times=0)


