# tests_ai2/test_calc.py
"""
calc.py модулийн pytest тестүүд.
Тестүүд calc.py-ийн docstring дэх СПЕЦИФИКАЦИ (oracle)-д тулгуурласан
тул кодын одоогийн үйлдлийг биш, зөв ёстой үйлдлийг шалгана.

Мэдэгдэж буй алдаа: total_score дахь `lab` дээд хязгаар кодод 50 байгаа ч
спецификацаар 40 байх ёстой. Үүнийг илрүүлдэг дөрвөн тестийг
xfail(strict=True)-аар тэмдэглэсэн. Алдааг засмагц тэд XPASS(strict) болж
унах тул тэмдэглэгээг арилгах хэрэгтэйг сануулна.
"""
import itertools
import sys
from pathlib import Path

import pytest

# calc.py-г өөрчлөхгүйгээр импортлох (tests_ai2/-ийн эцэг хавтаснаас)
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from calc import gpa, letter_grade, scholarship, total_score  # noqa: E402


# Мэдэгдэж буй алдааны тэмдэглэгээ (calc.py: `lab > 50`, спец: 0-40)
_LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason=(
        "calc.py алдаа: total_score нь lab > 50 гэж шалгадаг, харин "
        "спецификаци lab 0-40 гэж заасан тул 40 < lab <= 50 үед "
        "ValueError шидэх ёстой"
    ),
)


# --------------------------------------------------------------------------
# letter_grade
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (95, "A"),
        (90, "A"),
        (89.99, "B"),
        (85, "B"),
        (80, "B"),
        (79.99, "C"),
        (75, "C"),
        (70, "C"),
        (69.99, "D"),
        (65, "D"),
        (60, "D"),
        (59.99, "F"),
        (30, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# --------------------------------------------------------------------------
# gpa
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([90], 4.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([59.99], 0.0),
        ([0], 0.0),
        ([90, 80], 3.5),
        ([100, 0], 2.0),
        ([90, 80, 70, 60, 50], 2.0),
        ([95, 95, 95], 4.0),
        ([89.99, 90], 3.5),
        ([60, 60, 59], 2 / 3),
    ],
)
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [[101], [-1], [90, 101], [-5, 80, 70]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# --------------------------------------------------------------------------
# scholarship
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        # 100% тэтгэлэг: gpa>=3.8 ба credits>=15
        (4.0, 20, False, 100),
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 14, False, 70),     # credits заагаас доош
        (3.79, 15, False, 70),    # gpa заагаас доош
        # 70% тэтгэлэг: gpa>=3.4 ба credits>=12
        (3.8, 12, False, 70),
        (3.5, 13, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),     # credits заагаас доош
        (3.8, 11, False, 50),
        (3.39, 12, False, 50),    # gpa заагаас доош
        # 50% тэтгэлэг: gpa>=3.0
        (3.0, 0, False, 50),
        (3.2, 10, False, 50),
        (3.0, 20, False, 50),
        # Тэтгэлэггүй
        (2.99, 20, False, 0),
        (2.0, 15, False, 0),
        (0.0, 0, False, 0),
        # Зөрчилтэй бол үргэлж 0
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 10, True, 0),
        (0.0, 0, True, 0),
    ],
)
def test_scholarship_valid(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, violation",
    [
        (-0.01, 15, False),
        (-1, 15, False),
        (4.01, 15, False),
        (5, 15, False),
        (3.5, -1, False),
        (3.5, -0.5, False),
        (4.01, 15, True),         # зөрчилтэй ч гэсэн оролт буруу бол алдаа
        (3.5, -1, True),
    ],
)
def test_scholarship_invalid_input_raises(gpa_val, credits, violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, violation)


# --------------------------------------------------------------------------
# total_score
# --------------------------------------------------------------------------
@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (5, 20, 5, 5, 15, 50),
        (9, 35, 8, 7, 25, 84),
        (9.5, 39.5, 9.5, 9.5, 29.5, 97.5),
        # Лабын дээд заагийн яг дор (хүчинтэй)
        (10, 39.99, 10, 10, 30, 99.99),
    ],
)
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


_VALID = dict(att=5, lab=20, quiz1=5, quiz2=5, exam=15)


@pytest.mark.parametrize(
    "field, bad_value",
    [
        ("att", -1),
        ("att", -0.01),
        ("att", 10.01),
        ("att", 11),
        ("lab", -1),
        ("lab", -0.01),
        # Спец: lab 0-40. Доорх дөрөв нь кодын алдааг (lab > 50) илрүүлнэ.
        pytest.param("lab", 40.01, marks=_LAB_BUG),
        pytest.param("lab", 41, marks=_LAB_BUG),
        pytest.param("lab", 45, marks=_LAB_BUG),
        pytest.param("lab", 50, marks=_LAB_BUG),
        # Кодын одоогийн хязгаараас (50) давсан заагийн тестүүд
        ("lab", 50.01),
        ("lab", 51),
        ("quiz1", -1),
        ("quiz1", 10.01),
        ("quiz1", 11),
        ("quiz2", -1),
        ("quiz2", 10.01),
        ("quiz2", 11),
        ("exam", -1),
        ("exam", -0.01),
        ("exam", 30.01),
        ("exam", 31),
    ],
)
def test_total_score_out_of_range_raises(field, bad_value):
    args = {**_VALID, field: bad_value}
    with pytest.raises(ValueError):
        total_score(**args)


_BOUNDS = {
    "att": (0, 5, 10),
    "lab": (0, 20, 40),
    "quiz1": (0, 5, 10),
    "quiz2": (0, 5, 10),
    "exam": (0, 15, 30),
}


@pytest.mark.parametrize(
    "combo", list(itertools.product(*_BOUNDS.values())), ids=str
)
def test_total_score_always_between_0_and_100(combo):
    """Хүчинтэй оролтод үр дүн үргэлж 0-100 хооронд, нийлбэртэй тэнцүү."""
    result = total_score(*combo)
    assert 0 <= result <= 100
    assert result == pytest.approx(sum(combo))