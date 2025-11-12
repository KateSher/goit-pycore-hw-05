def input_error(func):
    """
    Декоратор для обробки помилок введення:
    повертає текст повідомлення замість падіння програми.
    """
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError as e:
            # відсутній контакт
            return str(e) if str(e) else "Contact not found."
        except ValueError as e:
            # некоректна кількість/формат аргументів
            return str(e) if str(e) else "Enter the argument for the command"
        except IndexError:
            # звернення до відсутнього елемента
            return "Enter the argument for the command"
    return inner


def parse_input(user_input):
    """
    Розбиває введений рядок на команду та аргументи.
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.lower(), args


@input_error
def add_contact(args, contacts):
    """add [name] [phone] -> додає контакт."""
    if len(args) != 2:
        raise ValueError("Give me name and phone please.")
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    """change [name] [new_phone] -> змінює телефон існуючого контакту."""
    if len(args) != 2:
        raise ValueError("Give me name and phone please.")
    name, phone = args
    if name not in contacts:
        raise KeyError("Contact not found.")
    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args, contacts):
    """phone [name] -> повертає номер телефону контакту."""
    if len(args) != 1:
        raise ValueError("Enter user name")
    name = args[0]
    if name not in contacts:
        raise KeyError("Contact not found.")
    return contacts[name]


@input_error
def show_all(contacts):
    """all -> повертає усі контакти рядками 'name: phone'."""
    if not contacts:
        return "No contacts saved."
    lines = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(lines)


def main():
    """
    Головний цикл бота:
    читає команду користувача, викликає відповідний обробник
    та виводить відповідь; завершує роботу на 'close' або 'exit'.
    """
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
