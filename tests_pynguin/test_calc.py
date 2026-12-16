#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_64 = calc_.scholarship(gpa_val=True, credits=True, has_violation=set())
    assert var_64 == 0
    var_65 = calc_.letter_grade(score=var_64)
    assert var_65 == "F"


def test_1():
    var_47 = calc_.scholarship(
        gpa_val=False, credits=True, has_violation=complex(957.790685, 446.10484)
    )
    assert var_47 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_47)


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=[-3668.26, -494.11])


def test_3():
    var_94 = False
    var_95 = calc_.total_score(
        att=var_94, lab=False, quiz1=var_94, quiz2=var_94, exam=var_94
    )
    assert var_95 == 0


def test_4():
    var_47 = calc_.scholarship(
        gpa_val=False, credits=True, has_violation=complex(957.790685, 446.10484)
    )
    assert var_47 == 0


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"O\xcb_\x9b@`\xca\xed\xb3F\xaf")


def test_6():
    var_64 = False
    var_85 = False
    var_86 = calc_.total_score(
        att=var_64, lab=False, quiz1=var_64, quiz2=var_64, exam=var_85
    )
    assert var_86 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1878,
            lab=calc_.letter_grade,
            quiz1={3346.56, "w5=urf"},
            quiz2=False,
            exam=var_85,
        )


def test_7():
    var_64 = calc_.scholarship(gpa_val=3.0, credits=60, has_violation=None)
    assert var_64 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_64,
            lab=var_64,
            quiz1=2391.65,
            quiz2=None,
            exam=complex(4127.916, 4852.3880514),
        )


def test_8():
    var_0 = tuple
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=420.66, credits=var_0, has_violation=var_0)


def test_9():
    var_59 = calc_.gpa(scores=[35])
    assert var_59 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_59)


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-2452.78, credits=dict, has_violation=[])


def test_11():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'<\xd8\xde\x8c"=\xf2\r\xb5,\xd6#\xe0\xa5m\x90\xcf#\x94')


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-583, has_violation=[])


def test_13():
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=-2452.78, quiz1=100, quiz2=[], exam={})


def test_14():
    var_64 = calc_.scholarship(gpa_val=True, credits=True, has_violation=set())
    assert var_64 == 0


def test_15():
    var_69 = bytes
    with pytest.raises(ValueError):
        calc_.total_score(
            att=10, lab=True, quiz1=636, quiz2=("JT`NvCu||}[zg\t*",), exam=var_69
        )


def test_16():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=813.39,
            quiz1=lambda *args, **kwargs: 1,
            quiz2=True,
            exam={-1763.63, "#vBix="},
        )


def test_17():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"R\\\xc7\xbb\x1e+w\xf2\x8b~j\xf3\x8b\xdb\x87\xbb")


def test_18():
    var_64 = calc_.scholarship(gpa_val=3.0, credits=60, has_violation=None)
    assert var_64 == 50


def test_19():
    var_64 = calc_.scholarship(gpa_val=True, credits=True, has_violation=set())
    assert var_64 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_64,
            lab=var_64,
            quiz1=-3684,
            quiz2=b"\x92\x08\nZ\x0cFI\xef\xe6",
            exam={"x7.S=b", True, True},
        )


def test_20():
    var_110 = 4
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_110, lab=var_110, quiz1=var_110, quiz2=var_110, exam=2387
        )


def test_21():
    var_94 = False
    var_97 = calc_.total_score(
        att=var_94, lab=False, quiz1=var_94, quiz2=var_94, exam=var_94
    )
    assert var_97 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=3, lab=var_97, quiz1=var_97, quiz2=-2366.61, exam=3289)


def test_22():
    var_84 = True
    var_85 = calc_.total_score(
        att=False, lab=var_84, quiz1=var_84, quiz2=var_84, exam=var_84
    )
    assert var_85 == 4
    var_87 = calc_.total_score(
        att=var_84, lab=False, quiz1=var_84, quiz2=var_84, exam=var_84
    )
    assert var_87 == 4
    var_90 = calc_.scholarship(gpa_val=var_87, credits=var_85, has_violation=set())
    assert var_90 == 50


def test_23():
    var_85 = True
    var_120 = calc_.total_score(
        att=False, lab=var_85, quiz1=var_85, quiz2=var_85, exam=var_85
    )
    assert var_120 == 4
    var_121 = calc_.total_score(
        att=var_85, lab=False, quiz1=var_85, quiz2=var_85, exam=var_85
    )
    assert var_121 == 4
    var_124 = calc_.scholarship(gpa_val=var_121, credits=var_120, has_violation=set())
    assert var_124 == 50
    var_125 = calc_.scholarship(gpa_val=var_120, credits=3423, has_violation=False)
    assert var_125 == 100


def test_24():
    var_64 = True
    var_125 = False
    var_126 = calc_.total_score(
        att=False, lab=var_125, quiz1=var_125, quiz2=var_125, exam=var_125
    )
    assert var_126 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_126, lab=var_125, quiz1=var_125, quiz2=var_64, exam=-1046.89
        )


def test_25():
    var_64 = True
    var_110 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_110,
            lab=var_110,
            quiz1=var_64,
            quiz2=2378.7,
            exam=lambda *args, **kwargs: 4339,
        )
