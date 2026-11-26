# Написание unit тестов для библиотеки `geometric_lib`

---

## 1. Цели и задачи тестирования

**Цель:** проверить корректность работы функций вычисления площади и периметра геометрических фигур библиотеки `geometric_lib` с помощью unit тестирования.

**Задачи:**
- Написать набор unit тестов для всех 4 файлов библиотеки.
- Проверить корректность вычислений на стандартных, дробных, больших и граничных входных данных.

---

## 2. Описание тестируемого продукта

`geometric_lib` - библиотека для вычисления величин геометрических фигур.

---

### Доступные фигуры

| Фигура | Файл |
| --- | --- |
| Прямоугольник | `rectangle.py` |
| Треугольник | `triangle.py` |
| Круг | `circle.py` |
| Квадрат | `square.py` |

Пример вызова из документации:
```python
res = area(5, 3)
print(res)  # 15
```

---

## 3. Область тестирования

Тестируются 8 функций из 4 модулей библиотеки:

| Модуль | Функция | Формула |
|---|---|---|
| `rectangle.py` | `area(a, b)` | S = a*b |
| `rectangle.py` | `perimeter(a, b)` | P = 2*(a+b) |
| `triangle.py` | `area(a, h)` | S = a*h/2 |
| `triangle.py` | `perimeter(a, b, c)` | P = a+b+c |
| `circle.py` | `area(r)` | S = π*r² |
| `circle.py` | `perimeter(r)` | C = 2*π*r |
| `square.py` | `area(a)` | S = a² |
| `square.py` | `perimeter(a)` | P = 4*a |

---

## 4. Стратегия тестирования

**Тип тестирования:** unit тестирование.

**Инструмент:** стандартная библиотека `unittest`.

**Метод:** тесты написаны на основе документации , без анализа внутренней реализации.

**Подход к выбору тестовых данных:**
- **Нормальные значения** - проверка вычислений для обычных положительных целых чисел.
- **Дробные значения** - проверка вычислений чисел с плавающей точкой.
- **Большие числа** - проверка вычислений для огромных чисел.
- **Граничные значения** - ноль (проверка поведения на нулевых аргументах).
- **Некорректные значения** - проверка отрицательных чисел с помощью декоратора `expectedFailure`, чтобы задокументировать отсутствие валидации входных данных в исходном коде.

**Структура тестовых файлов:**
- `test_rectangle.py` - тесты для прямоугольника.
- `test_triangle.py` - тесты для треугольника.
- `test_square.py` - тесты для квадрата.
- `test_circle.py` - тесты для круга.

---

## 5. Критерии приемки

Тестирование считается успешно завершённым при выполнении условий:

1. **Полнота покрытия:** Созданы тестовые файлы для всех 4 модулей, покрывающие все 8 функций библиотеки.
2. **Корректность вычислений:** Тесты на нормальные, дробные, нулевые и большие значения завершаются со статусом OK.
3. **Фиксация ограничений:** Отсутствие валидации входных данных задокументировано через `expectedFailure`.
4. **Отсутствие сбоев:** Команда тестирования выполняется без ошибок импорта и синтаксиса.

---

## 6. Ожидаемые результаты

**Отчёты о дефектах:**
Критических ошибок в математических вычислениях не ожидается. Единственным ограничением является отсутствие валидации входных параметров, что задокументировано через `expectedFailure`.

**Статусы тестирования:**
Ожидается, что тесты на нормальные, дробные, нулевые и большие значения завершатся со статусом `ok`. Тесты на отрицательные числа завершатся со статусом `expected failure`.

**Метрики качества:**
- Покрытие функций тестами: 100% (все 8 функций).
- Общее количество тестов: 38.
- Процент успешного прохождения тестов: 100%.

---

## 7. Актуальные результаты тестирования

Все тесты пройдены успешно (`ok` для всех тестов, кроме отрицательных чисел, у них результат `expected failure`):

test_area (test_circle.CircleTestCase.test_area) ... ok
test_area_float (test_circle.CircleTestCase.test_area_float) ... ok
test_area_large (test_circle.CircleTestCase.test_area_large) ... ok
test_area_negative (test_circle.CircleTestCase.test_area_negative) ... expected failure
test_area_zero (test_circle.CircleTestCase.test_area_zero) ... ok
test_perimeter (test_circle.CircleTestCase.test_perimeter) ... ok
test_perimeter_float (test_circle.CircleTestCase.test_perimeter_float) ... ok
test_perimeter_large (test_circle.CircleTestCase.test_perimeter_large) ... ok
test_perimeter_negative (test_circle.CircleTestCase.test_perimeter_negative) ... expected failure
test_perimeter_zero (test_circle.CircleTestCase.test_perimeter_zero) ... ok
test_area (test_rectangle.RectangleTestCase.test_area) ... ok
test_area_float (test_rectangle.RectangleTestCase.test_area_float) ... ok
test_area_large (test_rectangle.RectangleTestCase.test_area_large) ... ok
test_area_negative (test_rectangle.RectangleTestCase.test_area_negative) ... expected failure
test_area_zero (test_rectangle.RectangleTestCase.test_area_zero) ... ok
test_perimeter (test_rectangle.RectangleTestCase.test_perimeter) ... ok
test_perimeter_float (test_rectangle.RectangleTestCase.test_perimeter_float) ... ok
test_perimeter_large (test_rectangle.RectangleTestCase.test_perimeter_large) ... ok
test_perimeter_negative (test_rectangle.RectangleTestCase.test_perimeter_negative) ... expected failure
test_area (test_square.SquareTestCase.test_area) ... ok
test_area_large (test_square.SquareTestCase.test_area_large) ... ok
test_area_negative (test_square.SquareTestCase.test_area_negative) ... expected failure
test_area_zero (test_square.SquareTestCase.test_area_zero) ... ok
test_perimeter (test_square.SquareTestCase.test_perimeter) ... ok
test_perimeter_large (test_square.SquareTestCase.test_perimeter_large) ... ok
test_perimeter_negative (test_square.SquareTestCase.test_perimeter_negative) ... expected failure
test_perimeter_zero (test_square.SquareTestCase.test_perimeter_zero) ... ok
test_area (test_triangle.TriangleTestCase.test_area) ... ok
test_area_float (test_triangle.TriangleTestCase.test_area_float) ... ok
test_area_large (test_triangle.TriangleTestCase.test_area_large) ... ok
test_area_negative (test_triangle.TriangleTestCase.test_area_negative) ... expected failure
test_area_zero_a (test_triangle.TriangleTestCase.test_area_zero_a) ... ok
test_area_zero_h (test_triangle.TriangleTestCase.test_area_zero_h) ... ok
test_perimeter (test_triangle.TriangleTestCase.test_perimeter) ... ok
test_perimeter_float (test_triangle.TriangleTestCase.test_perimeter_float) ... ok
test_perimeter_large (test_triangle.TriangleTestCase.test_perimeter_large) ... ok
test_perimeter_negative (test_triangle.TriangleTestCase.test_perimeter_negative) ... expected failure
test_perimeter_zero (test_triangle.TriangleTestCase.test_perimeter_zero) ... ok

----------------------------------------------------------------------
Ran 38 tests in 0.010s

OK (expected failures=8)

---

## 8. Выводы из результатов тестирования

По результатам прогона тестов можно сделать следующие выводы:

1. **Корректность основной логики:** Библиотека успешно справляется с базовыми вычислениями площади и периметра для валидных входных данных (целые и дробные числа, положительные значения). Все позитивные тесты (happy path) пройдены успешно.
2. **Обработка граничных значений:** Программа корректно обрабатывает нулевые значения (площадь и периметр при стороне или радиусе равном 0 равны 0). Тесты на граничные значения прошли успешно.
3. **Баги:** В ходе тестирования обнаружен дефект, связанный с отсутствием валидации входных данных.Библиотека не проверяет входные аргументы на отрицательные значения. Например, `area(-4)` для квадрата возвращает `16`, а `perimeter(-4)` возвращает `-16`. Этот баг был зафиксирован в тестах с помощью декоратора `expectedFailure`. Это означает, что тесты специально падают, подтверждая наличие ошибки в исходном коде.