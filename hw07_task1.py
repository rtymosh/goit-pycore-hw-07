# Тема 10. Домашня робота. Розширене об'єктно-орієнтоване програмування в Python


# Привіт!

# Настав час об'єднати наші попередні домашні завдання в один функціональний проєкт.

# Сьогодні ви навчитеся:

# Створення класу Birthday з можливістю додавання поля для дня народження до контакту.
# Підтримки нового списку команд, зокрема обробки додавання та показу дня народження для контактів.
# Коректного закриття програми після виконання команди close або exit.


# Формат здачі:

# Розмістіть файли з розв'язанням у репозиторії goit-pycore-hw-07 та прикріпіть лінки до них у відповідь на домашнє завдання.
# Прикріпіть файл репозиторію у форматі zip у відповідь на домашнє завдання.
# 💡 ВАЖЛИВО
# Перегляньте Інструкцію щодо завантаження робочого файлу з репозиторію на Github


# Формат оцінювання:

# Оцінка від 0 до 100


# Поїхали!🚀


# Технічний опис завдання

# Крок 1

# По-перше, додамо додатковий функціонал до класів із попередньої домашньої роботи:

# Додайте поле birthday для дня народження в клас Record. Це поле має бути класу Birthday. Це поле не обов'язкове, але може бути тільки одне.
# class Birthday(Field):
#     def __init__(self, value):
#         try:
#             # Додайте перевірку коректності даних
#             # та перетворіть рядок на об'єкт datetime
#         except ValueError:
#             raise ValueError("Invalid date format. Use DD.MM.YYYY")

# class Record:
#     def __init__(self, name):
#         self.name = Name(name)
#         self.phones = []
#         self.birthday = None

# Додайте функціонал роботи з Birthday у клас Record, а саме функцію add_birthday, яка додає день народження до контакту.
# Додайте функціонал перевірки на правильність наведених значень для полів Phone, Birthday.
# Додайте й адаптуйте до класу AddressBook нашу функцію з четвертого домашнього завдання, тиждень 3, get_upcoming_birthdays, яка для контактів адресної книги повертає список користувачів, яких потрібно привітати по днях на наступному тижні.


# Тепер ваш бот повинен працювати саме з функціоналом класу AddressBook. Це значить, що замість словника contacts ми використовуємо book = AddressBook().


# Крок 2

# Для реалізації нового функціоналу також додайте функції-обробники з такими командами:

# add-birthday — додаємо до контакту день народження у форматі DD.MM.YYYY
# show-birthday — показуємо день народження контакту
# birthdays — повертає список користувачів, яких потрібно привітати по днях на наступному тижні
# @input_error
# def add_birthday(args, book):
#     # реалізація

# @input_error
# def show_birthday(args, book):
#     # реалізація

# @input_error
# def birthdays(args, book):
#     # реалізація


# Тож у фіналі наш бот повинен підтримувати такий список команд:

# add [ім'я] [телефон]: Додати або новий контакт з іменем і телефонним номером, або телефонний номер до контакту, який уже існує.
# change [ім'я] [старий телефон] [новий телефон]: Змінити телефонний номер для вказаного контакту.
# phone [ім'я]: Показати телефонні номери для вказаного контакту.
# all: Показати всі контакти в адресній книзі.
# add-birthday [ім'я] [дата народження]: Додати дату народження для вказаного контакту.
# show-birthday [ім'я]: Показати дату народження для вказаного контакту.
# birthdays: Показати дні народження, які відбудуться протягом наступного тижня.
# hello: Отримати вітання від бота.
# close або exit: Закрити програму.


# def main():
#     book = AddressBook()
#     print("Welcome to the assistant bot!")
#     while True:
#         user_input = input("Enter a command: ")
#         command, *args = parse_input(user_input)

#         if command in ["close", "exit"]:
#             print("Good bye!")
#             break

#         elif command == "hello":
#             print("How can I help you?")

#         elif command == "add":
#             # реалізація

#         elif command == "change":
#             # реалізація

#         elif command == "phone":
#             # реалізація

#         elif command == "all":
#             # реалізація

#         elif command == "add-birthday":
#             # реалізація

#         elif command == "show-birthday":
#             # реалізація

#         elif command == "birthdays":
#             # реалізація

#         else:
#             print("Invalid command.")


# Для прикладу розглянемо реалізацію команди add [ім'я] [телефон]. У функції main ми повинні додати обробку цієї команди у відповідне місце:

#          elif command == "add":
#             print(add_contact(args, book))


# Сама реалізація функції add_contact може виглядати таким чином:

# @input_error
# def add_contact(args, book: AddressBook):
#     name, phone, *_ = args
#     record = book.find(name)
#     message = "Contact updated."
#     if record is None:
#         record = Record(name)
#         book.add_record(record)
#         message = "Contact added."
#     if phone:
#         record.add_phone(phone)
#     return message


# Наша функція add_contact має два призначення: додавання нового контакту або оновлення телефону для контакту, що вже існує в адресній книзі.

# Параметри функції — це список аргументів args і сама адресна книга book.

# Спочатку функція розпаковує список args, отримуючи ім'я name і телефон phone з перших двох елементів списку. Решта аргументів ігнорується завдяки використанню *_. Далі метод find об'єкта book виконує пошук запису з іменем name. Якщо запис з таким іменем існує, метод повертає цей запис, інакше повертається None.
# Якщо запис не знайдено, то це новий контакт і функція створює новий об'єкт Record з іменем name і додає його до book викликом методу add_record. Після додавання нового запису змінній message присвоюється повідомлення "Contact added." успішності операції.
# Далі, незалежно від того, чи був запис знайдений або створений новий, до цього запису додається телефонний номер за допомогою методу add_phone, якщо він був наданий. На завершення функція повертає повідомлення про результат своєї роботи: "Contact updated.", якщо контакт був оновлений, або "Contact added.", якщо контакт був доданий. Для перехоплення помилок вводу та виведення відповідного повідомлення про помилку використовуємо декоратор @input_error.


# Критерії оцінювання:

# 1. Реалізувати всі вказані команди до бота.

# 2. Усі дані повинні виводитися у зрозумілому та зручному для користувача форматі.

# 3. Усі помилки, як-от неправильний ввід чи відсутність контакту, повинні оброблятися інформативно з відповідним повідомленням для користувача.

# 4. Валідація даних:

# Дата народження має бути у форматі DD.MM.YYYY.
# Телефонний номер має складатися з 10 цифр.
# 5. Програма повинна закриватися коректно після виконання команд close або exit.


from collections import UserDict
from datetime import datetime, timedelta
from typing import List, Callable


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    # реалізація класу
    pass


class Phone(Field):
    # реалізація класу
    def __init__(
        self, value
    ) -> None:  # validation of phone number in constructor of Phone class
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)


class Birthday(Field):
    def __init__(self, value):
        try:
            # Перевірка коректності даних та перетворення рядка на об'єкт datetime
            datetime_obj = datetime.strptime(value, "%d.%m.%Y")
            super().__init__(datetime_obj)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []  # list of Phone objects
        self.birthday = None

    # реалізація класу

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

    def add_phone(
        self, phone_number
    ) -> None:  # add a new phone to list of object phones at record class
        phone = Phone(phone_number)
        self.phones.append(phone)

    def remove_phone(
        self, phone_number
    ) -> None:  # remove a phone from list of object phones at record class
        self.phones = [phone for phone in self.phones if phone.value != phone_number]

    def edit_phone(
        self, old_phone_number, new_phone_number
    ) -> None:  # edit a phone in list of object phones at record class
        for phone in self.phones:
            if phone.value == old_phone_number:
                phone.value = new_phone_number
                break

    def find_phone(self, phone_number) -> Phone:  # find a phone and return Phone object
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def add_birthday(self, birthday_str: str) -> None:
        birthday = Birthday(birthday_str)
        self.birthday = birthday


class AddressBook(UserDict):
    # реалізація класу
    def add_record(self, record: Record) -> None:  # add a Record object to AddressBook
        self.data[record.name.value] = record

    def find(self, name: str) -> Record:  # find a Record object by name
        return self.data.get(name)

    def delete(self, name: str) -> None:  # delete a Record object by name
        if name in self.data:
            del self.data[name]

    def get_upcoming_birthdays(self) -> List[dict]:
        """Get list of birthdays in the next 7 days."""
        today = datetime.today().date()
        upcoming_birthdays = []

        for record in self.data.values():
            if record.birthday is None:
                continue

            # Get birthday date
            birthday_date = record.birthday.value.date()
            # Calculate birthday for this year
            birthday_this_year = birthday_date.replace(year=today.year)

            # If birthday has already occurred this year, consider next year
            if birthday_this_year < today:
                birthday_this_year = birthday_this_year.replace(year=today.year + 1)

            # Calculate days until birthday
            days_until_birthday = (birthday_this_year - today).days

            # Check if birthday is within the next 7 days
            if 0 <= days_until_birthday <= 7:
                celebration_date = birthday_this_year

                # If birthday falls on weekend, move to Monday
                if celebration_date.weekday() in (5, 6):  # Saturday or Sunday
                    days_to_monday = 7 - celebration_date.weekday()
                    celebration_date = celebration_date + timedelta(days=days_to_monday)

                upcoming_birthdays.append(
                    {
                        "name": record.name.value,
                        "congratulation_date": celebration_date.strftime("%d.%m.%Y"),
                    }
                )

        return upcoming_birthdays


# Decorator for error handling
def input_error(func: Callable) -> Callable:
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return f"Error: {str(e)}"
        except KeyError:
            return "Error: Contact not found."
        except IndexError:
            return (
                "Error: Invalid command format. Please provide all required arguments."
            )
        except Exception as e:
            return f"Error: {str(e)}"

    return inner


# Command handlers
def parse_input(user_input: str):
    """Parse user input into command and arguments."""
    parts = user_input.strip().split()
    command = parts[0].lower() if parts else ""
    args = parts[1:] if len(parts) > 1 else []
    return command, args


@input_error
def add_contact(args, book: AddressBook):
    """Add a new contact or add a phone to an existing contact."""
    if len(args) < 2:
        raise IndexError("Please provide name and phone.")
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args, book: AddressBook):
    """Change phone number for a contact."""
    if len(args) < 3:
        raise IndexError("Please provide name, old phone, and new phone.")
    name, old_phone, new_phone, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError(f"Contact {name} not found.")
    record.edit_phone(old_phone, new_phone)
    return "Contact updated."


@input_error
def show_phone(args, book: AddressBook):
    """Show phone numbers for a contact."""
    if len(args) < 1:
        raise IndexError("Please provide a name.")
    name = args[0]
    record = book.find(name)
    if record is None:
        raise KeyError(f"Contact {name} not found.")
    if not record.phones:
        return f"{name} has no phone numbers."
    phones = "; ".join(phone.value for phone in record.phones)
    return f"{name}: {phones}"


@input_error
def show_all(args, book: AddressBook):
    """Show all contacts."""
    if not book.data:
        return "Address book is empty."
    result = []
    for record in book.data.values():
        phones = "; ".join(phone.value for phone in record.phones)
        birthday_str = ""
        if record.birthday:
            birthday_str = f", birthday: {record.birthday.value.strftime('%d.%m.%Y')}"
        result.append(f"{record.name.value}: {phones}{birthday_str}")
    return "\n".join(result)


@input_error
def add_birthday(args, book: AddressBook):
    """Add birthday to a contact."""
    if len(args) < 2:
        raise IndexError("Please provide name and birthday (DD.MM.YYYY).")
    name, birthday, *_ = args
    record = book.find(name)
    if record is None:
        raise KeyError(f"Contact {name} not found.")
    record.add_birthday(birthday)
    return f"Birthday added for {name}."


@input_error
def show_birthday(args, book: AddressBook):
    """Show birthday for a contact."""
    if len(args) < 1:
        raise IndexError("Please provide a name.")
    name = args[0]
    record = book.find(name)
    if record is None:
        raise KeyError(f"Contact {name} not found.")
    if record.birthday is None:
        return f"{name} has no birthday set."
    return f"{name}'s birthday: {record.birthday.value.strftime('%d.%m.%Y')}"


@input_error
def birthdays(args, book: AddressBook):
    """Show upcoming birthdays for the next week."""
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No upcoming birthdays in the next week."
    result = ["Upcoming birthdays:"]
    for item in upcoming:
        result.append(f"{item['name']}: {item['congratulation_date']}")
    return "\n".join(result)


def main():
    """Main function to run the assistant bot."""
    book = AddressBook()
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, book))

        elif command == "change":
            print(change_contact(args, book))

        elif command == "phone":
            print(show_phone(args, book))

        elif command == "all":
            print(show_all(args, book))

        elif command == "add-birthday":
            print(add_birthday(args, book))

        elif command == "show-birthday":
            print(show_birthday(args, book))

        elif command == "birthdays":
            print(birthdays(args, book))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
