# Звіт до роботи

## Тема: Основи програмування на Python

## Мета роботи:
Навчитися застосовувати основні конструкції мови Python, виконати всі приклади та за допомогою AI створити власні приклади, які демонструють особливості конструкцій мови Python.

---

## Виконання роботи

Усі приклади виконано у ноутбуці [python_basics.ipynb](./python_basics.ipynb) у папці [lab2](./).

### Результати виконання завдань

#### 1. Основні типи даних (`str`, `int`, `float`, `list`, `dict`, `tuple`, `set`)
- Створили змінні базових і колекційних типів даних, перевірили їхні типи через `type(...)` та розширили власним прикладом профілю студента.
- << Примітка: у вихідному прикладі вираз `a + b` викликає `TypeError`, оскільки в Python не можна безпосередньо додавати `str` та `int`; для коректної роботи використано перетворення `str(b)`. >>

```python
a = "змінна з текстом"
a1 = 'a'
b = 1  # числова змінна
b1 = 1.1
c = ["a", 1, 1.25, "Слово", a]  # List
d = {"a": "Слово", "b": 1, a: b}  # Dict
e = ("a", a)  # Tuple
f = {"ss", a + " " + str(b)}  # Set

for name, val in [("a", a), ("a1", a1), ("b", b), ("b1", b1), ("c", c), ("d", d), ("e", e), ("f", f)]:
    print(f"{name} ({type(val).__name__}): {val}")

# Власний приклад
student_name = "Bohdan"
course_year = 2
average_grade = 94.5
subjects = ["Python", "Алгоритми", "Бази даних"]
unique_tags = {"python", "lab2", "python"}
profile = {"name": student_name, "year": course_year, "gpa": average_grade, "subjects": subjects}
coordinates = (49.8397, 24.0297)

print("\nВласний приклад:")
print("Профіль (dict):", profile)
print("Унікальні теги (set):", unique_tags)
print("Координати Львова (tuple):", coordinates)
```

- Програма вивела значення:

```text
a (str): змінна з текстом
a1 (str): a
b (int): 1
b1 (float): 1.1
c (list): ['a', 1, 1.25, 'Слово', 'змінна з текстом']
d (dict): {'a': 'Слово', 'b': 1, 'змінна з текстом': 1}
e (tuple): ('a', 'змінна з текстом')
f (set): {'ss', 'змінна з текстом 1'}

Власний приклад:
Профіль (dict): {'name': 'Bohdan', 'year': 2, 'gpa': 94.5, 'subjects': ['Python', 'Алгоритми', 'Бази даних']}
Унікальні теги (set): {'python', 'lab2'}
Координати Львова (tuple): (49.8397, 24.0297)
```

---

#### 2. Вбудовані константи та зарезервовані слова Python
- Вивели вбудовані константи `True`, `False`, `None`, `Ellipsis`, а також перелік зарезервованих слів через `help("keywords")` і порахували їхню кількість через `keyword.kwlist`.

```python
import keyword

print("Перша константа: ", True)
print(f"Як можна так робити вивід? {True}")
print("Друга константа (False):", False)
print("Третя константа (None):", None)
print("Четверта константа (Ellipsis):", Ellipsis)

print("\nСписок зарезервованих слів через help('keywords'):")
help("keywords")

print(f"Кількість зарезервованих слів у Python: {len(keyword.kwlist)}")
```

- Програма вивела значення:

```text
Перша константа:  True
Як можна так робити вивід? True
Друга константа (False): False
Третя константа (None): None
Четверта константа (Ellipsis): Ellipsis

Список зарезервованих слів через help('keywords'):

Here is a list of the Python keywords.  Enter any keyword to get more help.

False               class               global              or
None                continue            if                  pass
True                def                 import              raise
and                 del                 in                  return
as                  elif                is                  try
assert              else                lambda              while
async               except              lazy                with
await               finally             match               yield
break               for                 nonlocal            
case                from                not                 

Кількість зарезервованих слів у Python: 35
```

---

#### 3. Вбудовані функції
- Перевірили роботу `abs()` та додатково продемонстрували вбудовані функції `repr()`, `len()`, `min()`, `max()`, `sum()`, `round()`.

```python
print(abs(-12.5), f"є рівним {abs(12.5)}", "і якщо порівняти то: ", abs(-12.5) == abs(12.5))

numbers = [14, 3, 27, 8, 19]
sample_text = "Python\n3.15"

print("repr(sample_text):", repr(sample_text))
print("len(numbers):", len(numbers), "| min:", min(numbers), "| max:", max(numbers), "| sum:", sum(numbers))
print("round(3.14159, 2):", round(3.14159, 2))
```

- Програма вивела значення:

```text
12.5 є рівним 12.5 і якщо порівняти то:  True
repr(sample_text): 'Python\n3.15'
len(numbers): 5 | min: 3 | max: 27 | sum: 71
round(3.14159, 2): 3.14
```

---

#### 4. Цикли (`for`, `while`, list comprehension)
- Виконали приклад із `for ... else`, цикл `while` з оператором `continue`, перебір словника через `.items()` та генератор списку.

```python
letters = ["a", "b", "c"]
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")
else:
    print("Ця конструкція безглузда!")

print("\nНепарні числа від 1 до 7 через while:")
n = 0
while n < 7:
    n += 1
    if n % 2 == 0:
        continue
    print(n, end=" ")
print()

scores = {"Математика": 95, "Програмування": 100, "Фізика": 88}
for subject, score in scores.items():
    print(f"{subject}: {score} балів")

squares = [x ** 2 for x in range(1, 6)]
print("Квадрати чисел 1..5:", squares)
```

- Програма вивела значення:

```text
На позиції 0 знаходиться буква a
На позиції 1 знаходиться буква b
На позиції 2 знаходиться буква c
Ця конструкція безглузда!

Непарні числа від 1 до 7 через while:
1 3 5 7 
Математика: 95 балів
Програмування: 100 балів
Фізика: 88 балів
Квадрати чисел 1..5: [1, 4, 9, 16, 25]
```

---

#### 5. Розгалуження (`if / elif / else`, тернарний оператор, `match / case`)
- Протестували тернарний вираз із `randint(0, 1)`, багаторівневе розгалуження `if / elif / else` та конструкцію `match / case`.

```python
from random import randint

A = randint(0, 1)
print(f"Значить А={A}" if A else "Але може бути що А={}".format(A))

grade = 87
if grade >= 90:
    level = "Відмінно (A)"
elif grade >= 75:
    level = "Добре (B/C)"
elif grade >= 60:
    level = "Задовільно (D/E)"
else:
    level = "Незадовільно (F)"
print(f"Оцінка {grade} відповідає рівню: {level}")

command = "run"
match command:
    case "start" | "run":
        print("Запуск програми...")
    case "stop":
        print("Зупинка програми.")
    case _:
        print("Невідома команда.")
```

- Програма вивела значення:

```text
Але може бути що А=0
Оцінка 87 відповідає рівню: Добре (B/C)
Запуск програми...
```

---

#### 6. Конструкція `try -> except -> finally`
- Перевірили перехоплення ділення на нуль (`ZeroDivisionError`) та власний приклад із перехопленням `ValueError` і блоками `else` / `finally`.

```python
A = 0
try:
    print("Що буде якщо", 10 / A, "?")
except Exception as e:
    print("Невже це помилка > ", e)
finally:
    print("О це так на тобі!")

print("\nВласний приклад обробки винятку:")
raw_input_value = "12a"
try:
    parsed = int(raw_input_value)
except ValueError as err:
    print(f"Помилка перетворення '{raw_input_value}' у число: {err}")
else:
    print(f"Успішно перетворено: {parsed}")
finally:
    print("Блок перевірки завершено.")
```

- Програма вивела значення:

```text
Невже це помилка >  division by zero
О це так на тобі!

Власний приклад обробки винятку:
Помилка перетворення '12a' у число: invalid literal for int() with base 10: '12a'
Блок перевірки завершено.
```

---

#### 7. Контекстний менеджер `with`
- Зчитали кореневий `README.md` за допомогою `with open(...)` та продемонстрували запис і читання власного файлу [notes_demo.txt](./notes_demo.txt).

```python
from pathlib import Path

readme_path = Path("README.md") if Path("README.md").exists() else Path("../README.md")
with open(readme_path, "r", encoding="utf-8") as f:
    for idx, line in enumerate(f):
        print(f"{idx})> ", line.rstrip())

notes_path = Path("notes_demo.txt")
with open(notes_path, "w", encoding="utf-8") as f:
    f.write("Рядок 1: Python простий для читання.\n")
    f.write("Рядок 2: Менеджер with автоматично закриває файл.\n")

with open(notes_path, "r", encoding="utf-8") as f:
    print("\nВміст файлу notes_demo.txt:")
    for num, text in enumerate(f, start=1):
        print(f"  [{num}] {text.strip()}")
```

- Програма вивела значення:

```text
0)>  # lozovskiy

Вміст файлу notes_demo.txt:
  [1] Рядок 1: Python простий для читання.
  [2] Рядок 2: Менеджер with автоматично закриває файл.
```

---

#### 8. Лямбда-функції Python
- **Розуміння лямбда-функцій:** `lambda` — це анонімна функція в один рядок, яка не потребує `def` і `return`, а одразу повертає значення одного виразу. Найзручніше застосовувати її там, де потрібна коротка функція "на місці" — наприклад, як ключ сортування у `sorted()` або умова у `filter()`.

```python
def a_b_func(a, b):
    return a, b

this_is_lambda = lambda first, age: f'Цей код написав: {first}, Мені {age:10d} років'
print("Це просто функція:", a_b_func, "\nА це лямбда:", this_is_lambda)
print("Це її виклик:", this_is_lambda('Богдан', 1_00_000))
print(this_is_lambda(*a_b_func("a", 1)))

cities = [("Lviv", 717), ("Kyiv", 2952), ("Odesa", 1010), ("Ternopil", 225)]
sorted_by_pop = sorted(cities, key=lambda city: city[1], reverse=True)
large_cities = list(filter(lambda city: city[1] > 500, sorted_by_pop))

print("\nМіста за спаданням населення (тис.):", sorted_by_pop)
print("Міста з населенням > 500 тис.:", large_cities)
```

- Програма вивела значення:

```text
Це просто функція: <function a_b_func at 0x0000018640244E00> 
А це лямбда: <function <lambda> at 0x0000018640245220>
Це її виклик: Цей код написав: Богдан, Мені     100000 років
Цей код написав: a, Мені          1 років

Міста за спаданням населення (тис.): [('Kyiv', 2952), ('Odesa', 1010), ('Lviv', 717), ('Ternopil', 225)]
Міста з населенням > 500 тис.: [('Kyiv', 2952), ('Odesa', 1010), ('Lviv', 717)]
```

---

#### 9. Опис основ Python від AI (з урахуванням Jupyter Notebook) та виконання прикладу
- **Запит до AI:** пояснити основи Python для навчання з використанням Jupyter Notebook і надати виконуваний приклад коду.
- **Отримане пояснення AI:**
  1. У Jupyter Notebook код поділяється на комірки, а змінні та функції зберігаються в пам'яті ядра між запусками комірок.
  2. Python використовує динамічну типізацію та зрозумілі колекції (`list`, `tuple`, `dict`, `set`).
  3. Останній вираз у комірці виводиться автоматично без `print()`.
  4. Спискові включення, `lambda`-ключі для `max()`/`sorted()` та обробка винятків `try / except` дозволяють швидко тестувати логіку.

```python
def analyze_grades(student: str, grades: dict[str, int]) -> dict[str, object]:
    """Повертає зведену статистику оцінок студента."""
    if not grades:
        raise ValueError("Словник оцінок не може бути порожнім")
    avg = round(sum(grades.values()) / len(grades), 2)
    best_subject = max(grades, key=lambda subj: grades[subj])
    passed = [subj for subj, mark in grades.items() if mark >= 60]
    return {
        "student": student,
        "average": avg,
        "best_subject": best_subject,
        "passed_count": len(passed),
    }

sample_grades = {"Python": 98, "Git": 95, "Алгоритми": 90, "Математика": 86}
try:
    summary = analyze_grades("Bohdan", sample_grades)
    print("Підсумок аналізу:", summary)
except ValueError as err:
    print("Помилка даних:", err)

summary
```

- Програма вивела значення:

```text
Підсумок аналізу: {'student': 'Bohdan', 'average': 92.25, 'best_subject': 'Python', 'passed_count': 4}

{'student': 'Bohdan',
 'average': 92.25,
 'best_subject': 'Python',
 'passed_count': 4}
```

- Навчились: застосовувати базові типи даних, константи, вбудовані функції, цикли, розгалуження (включно з `match / case`), обробку винятків, контекстний менеджер `with` і `lambda`-функції у Jupyter Notebook.

---

## Висновок:

- ❓ **Що зроблено в роботі:** створено папку [lab2](./), виконано всі приклади основних конструкцій Python та власні доповнення у [python_basics.ipynb](./python_basics.ipynb), отримано й перевірено приклади від AI для роботи в Jupyter Notebook і оформлено звіт у [README.md](./README.md).
- ❓ **Чи досягнуто мети роботи:** так, усі основні конструкції Python опрацьовано практично та закріплено власними прикладами.
- ❓ **Які нові знання отримано:** закріплено різницю між змінними й незмінними колекціями (`list`, `tuple`, `dict`, `set`), роботу з `help("keywords")` та `keyword.kwlist`, використання `repr()`, циклів `for/while` і list comprehensions, `match / case`, блоків `try / except / else / finally`, менеджера `with` з кодуванням `utf-8` та `lambda`-виразів.
- ❓ **Чи вдалось відповісти на всі питання задані в ході роботи:** так, зокрема розібрано причину `TypeError` при додаванні `str + int` та пояснено принцип роботи `lambda`-функцій.
- ❓ **Чи вдалося виконати всі завдання:** так, усі обов'язкові й додаткові завдання виконано та перевірено запуском.
- ❓ **Чи виникли складності у виконанні завдання:** незначний нюанс виник із виразом `a + b` у прикладі множини `set` (несумісність `str` і `int`) та з кодуванням при відкритті файлів на Windows — обидві ситуації коректно вирішено (`str(b)` та `encoding="utf-8"`).
- ❓ **Чи подобається такий формат здачі роботи (Feedback):** так, виконання прикладів одразу в `.ipynb` із фіксацією результатів у `README.md` робить навчання інтерактивним і наочним.
- ❓ **Побажання для покращення (Suggestions):** у прикладі з `set` у завданні варто одразу зазначати `a + str(b)` або використовувати цей випадок як навмисну демонстрацію помилки `TypeError`.
