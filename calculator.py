DIGITS = 2

def calculate_simple_interest(principal, rate, time) -> float:
    if any([arg < 0 for arg in [principal, rate, time]]):
        raise ValueError("Аргументы должны быть неотрицательными")

    interest = principal * rate * time / 100
    return round(interest, DIGITS)


def calculate_compound_interest(principal, rate, time, n=1) -> float:
    if any([arg < 0 for arg in [principal, rate, time, n]]):
        raise ValueError("Аргументы должны быть неотрицательными")
    if not isinstance(n, int) or n == 0:
        raise ValueError("Значение n должно быть целым положительным числом")

    principal_plus_interest = principal * (1 + rate / (100 * n)) ** (n * time) # изначальная сумма + выплата по процентам
    return round(principal_plus_interest, DIGITS)


def calculate_tax(amount, tax_rate) -> float:
    if amount < 0:
        raise ValueError("Аргументы должны быть неотрицательными")
    if not 0 <= tax_rate <= 100:
        raise ValueError("Значение tax rate должно быть между 0 и 100")   

    tax = amount * tax_rate / 100
    return round(tax, DIGITS)
