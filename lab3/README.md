# Звіт до роботи

## Тема: Знайомство з ООП

## Мета роботи:
Навчитись використовувати основні принципи ООП, розглянути конструкції побудови класу та створення об'єктів та навчитись працювати з ними.

---

## Виконання роботи

Усі файли цієї роботи збережено в папці [lab3](./):
- скрипт [simple_class.py](./simple_class.py) (теорія та простий клас із конструктором);
- скрипт [my_name.py](./my_name.py);
- інтерактивний ноутбук [oop_intro.ipynb](./oop_intro.ipynb);
- файл результатів запису [users.txt](./users.txt).

### Результати виконання завдань

#### 1. Запуск початкової програми з класом `MyName`
- Скопіювали початковий код класу `MyName` у файл [my_name.py](./my_name.py) та запустили його командою `python lab3/my_name.py`.
- Програма вивела значення:

```text
Розпочинаємо створювати обєкти!
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x0000018315B98980> 
This is object attribute: Bohdan / 1
This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
This is <class 'method'> call: Bohdan@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x0000018315B78550> 
This is object attribute: Marta / 2
This is <class 'property'>: My name is Marta / Marta@itcollege.lviv.ua
This is <class 'method'> call: Marta@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x0000018315B787D0> 
This is object attribute: Anonymous / 4
This is <class 'property'>: My name is Anonymous / Anonymous@itcollege.lviv.ua
This is <class 'method'> call: Anonymous@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone! 
This is class variable <class 'int'>: from class 4 / from object 4
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
We are done. We create 4 names! ??? Why 4?
```

---

#### 2. Лекційні приклади ООП у Jupyter Notebook
- У файлі [oop_intro.ipynb](./oop_intro.ipynb) реалізовано та виконано лекційні приклади:
  - базовий клас `Student` з конструктором `__init__`, атрибутом класу `university` та атрибутами екземпляра;
  - клас `StudyGroup` із магічними методами `__str__`, `__repr__`, `__len__`;
  - клас `Temperature` із декораторами `@property`, `@classmethod`, `@staticmethod`;
  - імпорт та тестування модифікованого класу `MyName`.

---

#### 3. Відповіді на запитання та виконання індивідуальних завдань

1. **Чому коли передаємо значення `None` створюється об'єкт з іменем `Anonymous`?**
   У конструкторі `__init__` використовується тернарний вираз:
   `name if name is not None else self.anonymous_user().name`.
   Коли передано `None`, викликається `@classmethod anonymous_user(cls)`, який повертає екземпляр `cls("Anonymous")`, і його атрибут `.name` (`"Anonymous"`) присвоюється новому об'єкту.

2. **Як змінити текст привітання при виклику методу `say_hello()`?**
   Потрібно передати власний рядок аргументом у метод `say_hello("...")` (який має параметр за замовчуванням `message="Hello to everyone!"`), наприклад:
   ```python
   me.say_hello("Вітаю в ООП на Python!")
   ```

3. **Функція в класі, яка рахує кількість букв імені (`len()`):**
   Додано метод екземпляра `name_length(self) -> int`, який повертає `len(self.name)`.

4. **Порівняння кількості елементів у `names` та значення `total_names` — чому вони різні?**
   У початковому коді `len(names) == 3` (`("Bohdan", "Marta", None)`), але `MyName.total_names == 4`.
   << Причина: під час створення об'єкта для `None` конструктор викликає `self.anonymous_user()`, що створює тимчасовий об'єкт `MyName("Anonymous")` і збільшує `MyName.total_names` на 1 (`id=3`), після чого зовнішній `__init__` збільшує `MyName.total_names` ще на 1 (`id=4`). Аналогічно в модифікованій версії для 4 елементів `("Bohdan", "Marta", "lozovskyi", None)` маємо `len(names) == 4`, але `total_names == 5`. >>

5. **Модифікація `__init__` для першої великої літери та валідація `ValueError`:**
   У `__init__` додано перевірку `raw_name.isalpha()`, яка піднімає `ValueError("Ім'я може містити лише літери!")` для імен із цифрами чи спецсимволами, а також виклик `raw_name.capitalize()`, завдяки чому `"lozovskyi"` перетворюється на `"Lozovskyi"`.

6. **Модифікація `create_email`:**
   Метод отримав параметр `domain: str = "itcollege.lviv.ua"`, що дозволяє змінювати частину після `@`, наприклад `me.create_email("gmail.com")`.

7. **Нова властивість `full_name`:**
   Додано `@property def full_name(self) -> str`, що повертає рядок у форматі `"User #<id>: <name> (<email>)"`.

8. **Метод `save_to_file(filename="users.txt")`:**
   Реалізовано запис рядка `f"{self.full_name}\n"` у файл у режимі дозапису `"a"` з кодуванням `"utf-8"`.

- Модифікований скрипт [my_name.py](./my_name.py) після запуску вивів:

```text
Розпочинаємо створювати об'єкти!
>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x0000028391736120>
This is object attribute: Bohdan / id=1 / length=6
Full name property: User #1: Bohdan (Bohdan@itcollege.lviv.ua)
This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
Custom domain email: Bohdan@gmail.com
Custom say_hello: You say: Вітаю в ООП на Python!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
...
Кількість елементів у names: 4, а total_names: 5

Перевірка валідації імені з цифрами/символами:
Помилка для 'Bohdan123': Ім'я може містити лише літери!
Помилка для 'User@!': Ім'я може містити лише літери!

Вміст файлу users.txt:
User #1: Bohdan (Bohdan@itcollege.lviv.ua)
User #2: Marta (Marta@itcollege.lviv.ua)
User #3: Lozovskyi (Lozovskyi@itcollege.lviv.ua)
User #5: Anonymous (Anonymous@itcollege.lviv.ua)
```

- Навчились: створювати класи та об'єкти в Python, використовувати змінні класу та екземпляра, методи екземпляра, `@property`, `@classmethod`, `@staticmethod`, dunder-методи, виконувати валідацію даних у `__init__` і зберігати стан об'єктів у файл.

---

#### 4. Теорія по класах, конструктор `__init__` та простий приклад ([simple_class.py](./simple_class.py))
- **Клас (`class`)** — шаблон для створення об'єктів, що об'єднує дані (атрибути) та поведінку (методи).
- **Об'єкт (екземпляр)** — конкретна реалізація класу в пам'яті.
- **Конструктор (`__init__`)** — спеціальний метод, який автоматично викликається при створенні об'єкта та ініціалізує його початкові атрибути через `self`.

```python
class Book:
    def __init__(self, title: str, author: str, year: int) -> None:
        self.title = title
        self.author = author
        self.year = year

    def info(self) -> str:
        return f"«{self.title}» — {self.author} ({self.year})"


my_book = Book("Кобзар", "Тарас Шевченко", 1840)

print(my_book.info())
print("Назва:", my_book.title)
print("Автор:", my_book.author)
print("Рік:", my_book.year)
```

- Програма вивела значення:

```text
«Кобзар» — Тарас Шевченко (1840)
Назва: Кобзар
Автор: Тарас Шевченко
Рік: 1840
```

---

## Висновок:

- ❓ **Що зроблено в роботі:** створено папку [lab3](./), додано базовий приклад класу з конструктором у [simple_class.py](./simple_class.py), запущено вихідний код класу `MyName`, реалізовано лекційні приклади ООП у [oop_intro.ipynb](./oop_intro.ipynb), виконано всі модифікації та індивідуальні завдання у [my_name.py](./my_name.py), сформовано файл [users.txt](./users.txt) та оформлено цей звіт у [README.md](./README.md).
- ❓ **Чи досягнуто мети роботи:** так, принципи побудови класів і роботи з об'єктами в Python опановано практично.
- ❓ **Які нові знання отримано:** вивчено різницю між змінними класу та атрибутами екземпляра, принципи роботи `@property`, `@classmethod`, `@staticmethod`, dunder-методів (`__init__`, `__str__`, `__repr__`, `__len__`), валідацію даних через `ValueError` та збереження даних об'єктів у файл.
- ❓ **Чи вдалось відповісти на всі питання задані в ході роботи:** так, надано обґрунтовані відповіді на всі запитання (зокрема щодо `None -> Anonymous` та невідповідності `len(names)` і `total_names`).
- ❓ **Чи вдалося виконати всі завдання:** так, усі базові та індивідуальні завдання виконано і перевірено запуском.
- ❓ **Чи виникли складності у виконанні завдання:** складнощів не виникло; цікавим моментом було відстеження подвійного інкременту `total_names` при виклику `anonymous_user()` для `None`.
- ❓ **Чи подобається такий формат здачі роботи (Feedback):** так, поєднання скрипта `.py`, інтерактивного `.ipynb` та структурованого звіту дає змогу і пояснити теорію, і підтвердити роботу коду.
- ❓ **Побажання для покращення (Suggestions):** у майбутньому було б цікаво додати до такого завдання базове наслідування класів (наприклад, підклас `AdminUser(MyName)`).
