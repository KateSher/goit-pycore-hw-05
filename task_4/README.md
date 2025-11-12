# Консольний бот-помічник (з декоратором обробки помилок)

CLI-бот для керування контактами. Додано декоратор **`input_error`**, який перехоплює помилки вводу
(`KeyError`, `ValueError`, `IndexError`) у функціях-обробниках та повертає зрозумілі повідомлення, не перериваючи роботу програми.

## Підтримувані команди
- `hello` → `How can I help you?`
- `add <name> <phone>` → додати контакт
- `change <name> <new_phone>` → змінити номер контакту
- `phone <name>` → показати номер
- `all` → показати всі контакти
- `close` / `exit` → завершити роботу (`Good bye!`)

## Обробка помилок (приклади повідомлень)
- Немає або недостатньо аргументів для `add`/`change`: **`Give me name and phone please.`**
- Немає аргументу для `phone`: **`Enter user name`**
- Інші ситуації з браком аргументів/індексацією: **`Enter the argument for the command`**
- Невідомий контакт: **`Contact not found.`**
- Невідома команда: **`Invalid command.`** (обробляється в `main`)

## Приклад сесії
```
Welcome to the assistant bot!
Enter a command: add
Give me name and phone please.

Enter a command: add Bob
Give me name and phone please.

Enter a command: add Jime 0501234356
Contact added.

Enter a command: phone
Enter user name

Enter a command: phone Jime
0501234356

Enter a command: all
Jime: 0501234356

Enter a command: close
Good bye!
```
