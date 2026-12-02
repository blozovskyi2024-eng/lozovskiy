from pathlib import Path


class MyName:
    """Опис класу / Документація"""

    total_names = 0  # Class Variable

    def __init__(self, name=None) -> None:
        """Ініціалізація класу з перевіркою літер та приведенням першої літери до великої."""
        raw_name = name if name is not None else self.anonymous_user().name
        if not isinstance(raw_name, str) or not raw_name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        self.name = raw_name.capitalize()
        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        """Повертає привітання з іменем."""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Повертає email за замовчуванням."""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає повний запис користувача у форматі User #<id>: <name> (<email>)."""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain: str = "itcollege.lviv.ua") -> str:
        """Формує email із можливістю змінити домен після @."""
        return f"{self.name}@{domain}"

    def name_length(self) -> int:
        """Повертає кількість літер в імені."""
        return len(self.name)

    def save_to_file(self, filename: str = "users.txt") -> None:
        """Додає рядок із записом користувача у файл."""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(f"{self.full_name}\n")

    @classmethod
    def anonymous_user(cls):
        """Створює анонімного користувача."""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Статичний метод для виводу привітання."""
        return f"You say: {message}"


if __name__ == "__main__":
    print("Розпочинаємо створювати об'єкти!")

    names = ("Bohdan", "Marta", "lozovskyi", None)
    all_names = {name: MyName(name) for name in names}

    users_file = Path(__file__).parent / "users.txt"
    if users_file.exists():
        users_file.unlink()

    for name, me in all_names.items():
        me.save_to_file(str(users_file))
        print(f"""{">*<" * 20}
This is object: {me}
This is object attribute: {me.name} / id={me.my_id} / length={me.name_length()}
Full name property: {me.full_name}
This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
Custom domain email: {me.create_email("gmail.com")}
Custom say_hello: {me.say_hello("Вітаю в ООП на Python!")}
This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
{"<*>" * 20}""")

    print(f"Кількість елементів у names: {len(names)}, а total_names: {MyName.total_names}")

    print("\nПеревірка валідації імені з цифрами/символами:")
    for bad_name in ("Bohdan123", "User@!"):
        try:
            MyName(bad_name)
        except ValueError as err:
            print(f"Помилка для '{bad_name}': {err}")

    print("\nВміст файлу users.txt:")
    print(users_file.read_text(encoding="utf-8"), end="")
