import pytest
from hypothesis import given, example, strategies as st
import calc


# Туршилтын өгөгдөл үүсгэх
score = st.floats(0, 100, allow_nan=False)
grades = st.lists(score, min_size=1, max_size=30)
points = st.floats(0, 4, allow_nan=False)
credits = st.integers(0, 60)

# Ирц, лаб, сорил 1, сорил 2, шалгалтын дээд оноо
limits = (10, 40, 10, 10, 30)

valid = st.tuples(
    *(st.integers(0, high) for high in limits)
)


# 1. Үсгэн дүн зөв олонлогт байх
@given(score)
def test_letter_set(value):
    assert calc.letter_grade(value) in {
        "A", "B", "C", "D", "F"
    }


# 2. Буруу оноонд ValueError гарах
@given(st.integers(max_value=-1) |
       st.integers(min_value=101))
def test_invalid_grade(value):
    with pytest.raises(ValueError):
        calc.letter_grade(value)


# 3. Голч 0-4 хооронд байх
@given(grades)
def test_gpa_range(values):
    assert 0 <= calc.gpa(values) <= 4


# 4. Дүнгийн дараалал өөрчлөгдсөн ч голч хэвээр байх
@given(grades)
def test_gpa_reversed(values):
    assert calc.gpa(values) == calc.gpa(values[::-1])


# 5. Хоосон жагсаалтад алдаа гарах
def test_empty_gpa():
    with pytest.raises(ValueError):
        calc.gpa([])


# 6. Зөрчилтэй бол тэтгэлэг авахгүй
@given(points, credits)
def test_violation(g, c):
    assert calc.scholarship(g, c, True) == 0


# 7. Голч өсөхөд тэтгэлэг буурахгүй
@given(points, points, credits)
def test_scholarship_monotone(a, b, c):
    low, high = sorted((a, b))

    assert calc.scholarship(low, c, False) <= \
        calc.scholarship(high, c, False)


# 8. Буруу голч болон кредит шалгах
@given(
    st.sampled_from([(-1, 12), (5, 15), (3, -1)]),
    st.booleans()
)
def test_invalid_scholarship(pair, violation):
    with pytest.raises(ValueError):
        calc.scholarship(*pair, violation)


# 9. Нийт оноо 0-100 хооронд байх
@given(valid)
def test_total(values):
    result = calc.total_score(*values)

    assert result == sum(values)
    assert 0 <= result <= 100


# 10. Талбар бүрийн доод хязгаарыг шалгах
@pytest.mark.parametrize(
    "index",
    range(5),
    ids=["att", "lab", "quiz1", "quiz2", "exam"]
)
@given(values=valid, distance=st.integers(1, 100))
def test_below_minimum(index, values, distance):
    args = list(values)
    args[index] = -distance

    with pytest.raises(ValueError):
        calc.total_score(*args)


# 11. Талбар бүрийн дээд хязгаарыг шалгах
@pytest.mark.parametrize(
    "index",
    [
        0,
        pytest.param(
            1,
            marks=pytest.mark.xfail(
                strict=True,
                reason="Лабын оноо 41 үед ValueError гарах ёстой"
            )
        ),
        2,
        3,
        4
    ],
    ids=["att", "lab", "quiz1", "quiz2", "exam"]
)
@given(values=valid, distance=st.integers(1, 100))
@example(values=(0, 0, 0, 0, 0), distance=1)
def test_above_maximum(index, values, distance):
    args = list(values)
    args[index] = limits[index] + distance

    with pytest.raises(ValueError):
        calc.total_score(*args)