def _validate(amount, annual_rate, years):
    if amount <= 0:
        raise ValueError("Сумма кредита должна быть больше 0")
    if annual_rate < 0:
        raise ValueError("Ставка не может быть отрицательной")
    if years <= 0:
        raise ValueError("Срок должен быть больше 0")


def monthly_payment(amount, annual_rate, years):
    """Аннуитетный ежемесячный платёж."""
    _validate(amount, annual_rate, years)
    months = int(years * 12)
    rate = annual_rate / 100 / 12
    if rate == 0:
        return amount / months
    factor = (1 + rate) ** months
    return amount * rate * factor / (factor - 1)


def total_payment(amount, annual_rate, years):
    """Общая сумма выплат за весь срок."""
    months = int(years * 12)
    return monthly_payment(amount, annual_rate, years) * months


def overpayment(amount, annual_rate, years):
    """Переплата по кредиту."""
    return total_payment(amount, annual_rate, years) - amount


def years_to_months(years: int | float) -> int:
    if isinstance(years, bool) or years <= 0:
        raise ValueError("years must be positive")
    return int(round(years * 12))
