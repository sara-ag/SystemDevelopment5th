"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 3
        expected = 7

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 4
        b = 5
        expected = 20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 7
        b = 2
        expected = 3.5

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected


@pytest.fixture
def calc():
    return Calculator()


@pytest.mark.parametrize("a,b,expected", [
    (-5, 3, -8), (5, -3, 8), (-5, -3, -2),
    (0, 5, -5), (5, 0, 5), (2.5, 0.75, 1.75),
])
def test_subtract_other_numbers(calc, a, b, expected):
    result = calc.subtract(a, b)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [
    (-4, 5, -20), (4, -5, -20), (-4, -5, 20),
    (0, 5, 0), (5, 0, 0), (2.5, 1.5, 3.75),
])
def test_multiply_other_numbers(calc, a, b, expected):
    result = calc.multiply(a, b)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [
    (-7, 2, -3.5), (7, -2, -3.5), (-7, -2, 3.5),
    (0, 5, 0), (3, 1, 3), (2.5, 0.5, 5),
])
def test_divide_other_numbers(calc, a, b, expected):
    result = calc.divide(a, b)
    assert result == pytest.approx(expected)


def test_divide_by_zero(calc):
    with pytest.raises(ValueError, match="^Cannot divide by zero$"):
        calc.divide(5, 0)


# Check both operands separately just outside the valid input range.
@pytest.mark.parametrize("operation", ["add", "subtract", "multiply", "divide"])
@pytest.mark.parametrize("a,b", [
    (1000001, 1), (-1000001, 1),
    (1, 1000001), (1, -1000001),
])
def test_invalid_input(calc, operation, a, b):
    with pytest.raises(InvalidInputException, match="^Input value must be between -1000000 and 1000000$"):
        getattr(calc, operation)(a, b)


# The range is inclusive. Check each exact boundary in both operand positions.
# Results are not limited: the range applies to inputs only.
@pytest.mark.parametrize("operation,a,b,expected", [
    ("add", 1000000, 1, 1000001),
    ("add", -1000000, -1, -1000001),
    ("add", 1, 1000000, 1000001),
    ("add", -1, -1000000, -1000001),
    ("subtract", 1000000, -1, 1000001),
    ("subtract", -1000000, 1, -1000001),
    ("subtract", 1, 1000000, -999999),
    ("subtract", -1, -1000000, 999999),
    ("multiply", 1000000, 2, 2000000),
    ("multiply", -1000000, 2, -2000000),
    ("multiply", 2, 1000000, 2000000),
    ("multiply", 2, -1000000, -2000000),
    ("divide", 1000000, 2, 500000),
    ("divide", -1000000, 2, -500000),
    ("divide", 1, 1000000, 0.000001),
    ("divide", 1, -1000000, -0.000001),
])
def test_valid_boundary(calc, operation, a, b, expected):
    result = getattr(calc, operation)(a, b)
    assert result == pytest.approx(expected)
