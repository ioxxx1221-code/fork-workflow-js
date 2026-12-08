"""دوال حساب المجموع: مجموع عناصر قائمة، ومجموع خانات رقم صحيح."""

from collections.abc import Iterable
from numbers import Number


def sum_numbers(numbers: Iterable[Number]) -> Number:
    """يرجع مجموع الأرقام في أي iterable (قائمة، tuple، generator...).

    القائمة الفارغة تعطي 0. العنصر غير الرقمي يرفع TypeError.
    """
    total = 0
    for n in numbers:
        total += n
    return total


def sum_digits(n: int) -> int:
    """يرجع مجموع خانات عدد صحيح، والإشارة السالبة تُهمَل (1234 -> 10).

    يرفع TypeError لغير الأعداد الصحيحة (بما فيها float وbool).
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError(f"expected int, got {type(n).__name__}")
    return sum(int(d) for d in str(abs(n)))
