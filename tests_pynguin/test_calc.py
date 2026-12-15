#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_8 = calc_.letter_grade(score=True)
    assert var_8 == "F"


def test_1():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-369.97)


def test_2():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_20 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_20 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_58 = calc_.scholarship(
        gpa_val=False, credits=var_20, has_violation=(True, False, True)
    )
    assert var_58 == 0


def test_3():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_20 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_20 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_56 = calc_.scholarship(gpa_val=var_0, credits=var_20, has_violation=var_0)
    assert var_56 == 0
    var_57 = list
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1125, credits=True, has_violation=var_57)


def test_4():
    var_0 = lambda *args, **kwargs: -278
    with pytest.raises(ValueError):
        calc_.total_score(att=-369.97, lab=var_0, quiz1=var_0, quiz2=var_0, exam=True)


def test_5():
    var_31 = calc_.letter_grade(score=70)
    assert var_31 == "C"
    var_33 = calc_.gpa(scores=(True,))
    assert var_33 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_6():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_20 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_20 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_7():
    var_28 = calc_.letter_grade(score=True)
    assert var_28 == "F"
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_8():
    var_27 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1172.19,
            lab=var_27,
            quiz1='\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n:D:F',
            quiz2=b"s\xe8\xce\xe1\xe5*#@",
            exam=None,
        )


def test_9():
    var_0 = 3.4
    var_66 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_66 == 50


def test_10():
    var_68 = calc_.scholarship
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=12, credits={}, has_violation=var_68)


def test_11():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b">\xa8\xbf\x8cX\x922\x99Y\x04\xc4\x16\xb2vk3\x99")


def test_12():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=1487,
            quiz2=var_0,
            exam=b"\x8dA1\xa1\xab\x14\x81,Sp/",
        )


def test_13():
    var_31 = calc_.letter_grade(score=70)
    assert var_31 == "C"


def test_14():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=3.8,
            credits=-1011.76,
            has_violation=complex(-3716.841, -3295.138322),
        )


def test_15():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=591)


def test_16():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_66 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_66 == 0


def test_17():
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=2832, quiz1={}, quiz2=True, exam=None)


@pytest.mark.xfail(strict=True)
def test_18():
    var_31 = calc_.letter_grade(score=100)
    assert var_31 == "A"
    var_34 = repr
    calc_.scholarship(gpa_val=(False, True), credits=var_34, has_violation=var_34)


def test_19():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=-943, quiz1=set(), quiz2=None, exam=var_0)


def test_20():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=-4478.93, quiz2=1293, exam="F")


def test_21():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"EX\xfb\xfa3\x96\x93\xa7\xdbPM\x1d")


def test_22():
    var_0 = 4.0
    var_66 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_66 == 50


def test_23():
    var_0 = 6.759071463210099
    var_101 = -1.6725616491232573
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_101)


def test_24():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=var_0, quiz1=var_0, quiz2=3632, exam=calc_.letter_grade
        )


def test_25():
    var_0 = calc_.gpa(scores=(True,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=-1363.79, exam=None)


def test_26():
    var_0 = 4.0
    var_74 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_74 == 50
    var_75 = calc_.scholarship(gpa_val=var_0, credits=var_74, has_violation=[])
    assert var_75 == 100


@pytest.mark.xfail(strict=True)
def test_27():
    var_0 = 4.0
    var_117 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=False)
    assert var_117 == 50
    var_118 = calc_.scholarship(gpa_val=3.4, credits=var_117, has_violation=None)
    assert var_118 == 70
    var_119 = list
    calc_.scholarship(gpa_val=var_119, credits=var_119, has_violation=3)
