import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax


def test_calculate_simple_interest_positive():
    assert calculate_simple_interest(100000, 15, 2) == 30000.00
    assert calculate_simple_interest(234567.0, 11.5, 0.5) == 13487.60


def test_calculate_simple_interest_edge_cases():
    assert calculate_simple_interest(0, 15, 2) == 0.00
    assert calculate_simple_interest(100000, 0, 2) == 0.00
    assert calculate_simple_interest(100000, 15, 0) == 0.00


def test_calculate_simple_interest_negative():
    with pytest.raises(ValueError) as e:
        calculate_simple_interest(-100000, 15, 2)
        assert str(e) == "Аргументы должны быть неотрицательными"
    
    with pytest.raises(ValueError) as e:
        calculate_simple_interest(100000, -15, 2)
        assert str(e) == "Аргументы должны быть неотрицательными"

    with pytest.raises(ValueError) as e:
        calculate_simple_interest(100000, 15, -2)
        assert str(e) == "Аргументы должны быть неотрицательными"


def test_calculate_compound_interest_positive():
    assert calculate_compound_interest(100000, 15, 2, 2) == 133546.91 # (100000 + 33546.91)
    assert calculate_compound_interest(234567.0, 11.5, 0.5, 4) == 248248.49 # (234567.0 + 13681.49)


def test_calculate_compound_interest_edge_cases():
    assert calculate_simple_interest(100000, 15, 2) == 30000.00
    assert calculate_simple_interest(0, 15, 2) == 0.00
    assert calculate_simple_interest(100000, 0, 2) == 0.00
    assert calculate_simple_interest(100000, 15, 0) == 0.00


def test_calculate_compound_interest_negative():
    with pytest.raises(ValueError) as e:
        calculate_compound_interest(-100000, 15, 2)
        assert str(e) == "Аргументы должны быть неотрицательными"
    
    with pytest.raises(ValueError) as e:
        calculate_compound_interest(100000, -15, 2)
        assert str(e) == "Аргументы должны быть неотрицательными"

    with pytest.raises(ValueError) as e:
        calculate_compound_interest(100000, 15, -2)
        assert str(e) == "Аргументы должны быть неотрицательными"
        
    with pytest.raises(ValueError) as e:
        calculate_compound_interest(100000, 15, 2, 0)
        assert str(e) == "Значение n должно быть целым положительным числом"


def test_calculate_tax_positive():
    assert calculate_tax(3000, 19) == 570.00
    assert calculate_tax(12345.6, 24.7) == 3049.36


def test_calculate_tax_edge_cases():
    assert calculate_tax(0, 10) == 0.00
    assert calculate_tax(500, 0) == 0.00
    assert calculate_tax(500, 100) == 500.00


def test_calculate_tax_negative():
    with pytest.raises(ValueError) as e:
        calculate_tax(-3000, 19)
        assert str(e) == "Аргументы должны быть неотрицательными"
        
    with pytest.raises(ValueError) as e:
        calculate_tax(3000, -19)
        assert str(e) == "Значение tax rate должно быть между 0 и 100"

    with pytest.raises(ValueError) as e:
        calculate_tax(3000, 101)
        assert str(e) == "Значение tax rate должно быть между 0 и 100"
