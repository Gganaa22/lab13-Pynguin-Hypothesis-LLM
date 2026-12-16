# AI 2 – Claude

- AI туслах: Claude
- Загвар: Claude Sonnet 5.5 (Medium)
- Огноо: 2026-12-17
- Оролт: calc.py

## Эхний prompt

Энэ Python модульд орчин үеийн pytest тестүүд бичиж өг.

Шаардлага:
1. calc.py файлын docstring-д байгаа спецификацийг
   үндэслэж тест бичих.
2. Бүх дөрвөн функцийг шалгах.
3. Заагийн утгуудыг шалгах.
4. Хүчинтэй болон хүчингүй оролтуудыг шалгах.
5. pytest.mark.parametrize ашиглах.
6. calc.py файлыг өөрчлөхгүй.
7. Эхний туршилтад xfail ашиглахгүй.
8. tests_ai2/test_calc.py файлын бүрэн кодыг өг.


## Хоёр дахь prompt

Өмнөх үүсгэсэн тестүүдийг ажиллуулахад дараах
үр дүн гарсан.

Нийт тест: 342
Passed: 338
Failed: 4
Line coverage: 100%
Branch coverage: 100%
Missing: байхгүй

Унасан тестүүд:
test_total_score_out_of_range_raises[lab-40.01]
test_total_score_out_of_range_raises[lab-41]
test_total_score_out_of_range_raises[lab-45]
test_total_score_out_of_range_raises[lab-50]

Алдаа:
Failed: DID NOT RAISE <class 'ValueError'>

Хоёр дахь давталтын шаардлага:

1. Унасан дөрвөн тестийг calc.py-ийн docstring
   дэх спецификацитай харьцуулж дүгнэ.
2. Кодын алдааг илрүүлсэн тестүүдийг устгахгүй.
3. Зөвхөн тухайн дөрвөн параметрт pytest.param
   болон pytest.mark.xfail(strict=True, reason=...)
   ашиглан тэмдэглэ.
4. Хамралт 100% байгаа тул lab=39.99, lab=50.01,
   lab=51 зэрэг нэмэлт заагийн тест оруул.
5. Өмнөх тестүүдийг хадгал.
6. calc.py-г өөрчлөхгүй.
7. tests_ai2/test_calc.py файлын шинэчилсэн
   бүрэн кодыг өг.