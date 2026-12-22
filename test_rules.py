import pytest

from rules import can_create, order_status

LIMIT_CASES = [
    (3, 150, True),
    (2,100,True),
    (2,99,False)
]

SPECIAL_CASES = [
    (150, "ready"),
    (99,"on_hold")
]


# Don't change anything below this line.


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = can_create(people, total_sar)
    # Assert
    assert result is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = order_status(total_sar)
    # Assert
    assert result == expected
