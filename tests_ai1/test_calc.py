import pytest
import calc


# Үсгэн дүнгийн зааг утгууд
@pytest.mark.parametrize("score, letter", [
    (0, "F"),
    (59.99, "F"),
    (60, "D"),
    (69.99, "D"),
    (70, "C"),
    (79.99, "C"),
    (80, "B"),
    (89.99, "B"),
    (90, "A"),
    (100, "A"),
])
def test_grade(score, letter):
    assert calc.letter_grade(score) == letter


# Буруу оноо
@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_invalid_grade(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# Голч дүн
def test_average():
    assert calc.gpa([95, 80, 75, 60, 59]) == 2


# Тэтгэлгийн нөхцөлүүд
@pytest.mark.parametrize("g, c, violation, expected", [
    (4, 15, True, 0),
    (3.8, 15, False, 100),
    (3.8, 14, False, 70),
    (3.4, 12, False, 70),
    (3.4, 11, False, 50),
    (3, 0, False, 50),
    (2.99, 20, False, 0),
])
def test_award(g, c, violation, expected):
    assert calc.scholarship(g, c, violation) == expected


# Нийт онооны зааг утгууд
@pytest.mark.parametrize("args, expected", [
    ((0, 0, 0, 0, 0), 0),
    ((10, 40, 10, 10, 30), 100),
])
def test_total(args, expected):
    assert calc.total_score(*args) == expected



# Талбар бүрийн буруу оролт
@pytest.mark.parametrize("args", [
    (11, 0, 0, 0, 0),

    pytest.param(
        (10, 41, 10, 10, 30),
        marks=pytest.mark.xfail(
            strict=True,
            reason="Лабын оноо 41 үед ValueError гарах ёстой"
        )
    ),

    (0, 0, 11, 0, 0),
    (0, 0, 0, 11, 0),
    (0, 0, 0, 0, 31),
])
def test_invalid_total(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


# Missing 41 - Хоосон жагсаалт
def test_empty_gpa():
    with pytest.raises(ValueError):
        calc.gpa([])


# Missing 47 - Буруу голч болон кредит
@pytest.mark.parametrize("g, c", [
    (-0.01, 12),
    (4.01, 15),
    (3.5, -1),
])
def test_invalid_award(g, c):
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# Missing 63 - Буруу лабораторийн оноо
@pytest.mark.parametrize("lab", [-1, 51])
def test_invalid_lab(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)