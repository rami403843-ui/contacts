contacts = {}

def check_phone(phone):
    parts = phone.split(".")
    if len(parts) != 3:
        return False
    for part in parts:
        if len(part) != 3 or not part.isdigit():
            return False
    return True

def add_contact():
    name = input("Имя контакта:")
    phone = input("Номер телефона (формат 665.776.334):")
    if check_phone(phone):
        contacts[name] = phone
        print(f"Контакт '{name}' добавлен")
    else:
        print("Неверный формат номера! Нужно 9 цифр через точки, например 665.776.334")

def show_contacts():
    if not contacts:
        print("Список контактов пуст")
    else:
        for name, phone in contacts.items():
            print(f"{name}: {phone}")

def find_contact():
    name = input("Имя контакта для поиска:")
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print(f"Контакт '{name}' не найден")

def edit_contact():
    name = input("Имя контакта для изменения:")
    if name in contacts:
        phone = input("Новый номер телефона (формат 665.776.334):")
        if check_phone(phone):
            contacts[name] = phone
            print(f"Контакт '{name}' изменен на номер {phone}")
        else:
            print("Неверный формат номера! Нужно 9 цифр через точки, например 665.776.334")
    else:
        print(f"Контакт '{name}' не найден")

def delete_contact():
    name = input("Имя для удаления:")
    if name in contacts:
        del contacts[name]
        print(f"Контакт '{name}' удален")
    else:
        print(f"Контакт '{name}' не найден")

def main():
    while True:
        print("\nМеню")
        print("1. Добавить контакт")
        print("2. Показать все контакты")
        print("3. Найти контакт")
        print("4. Изменить контакт")
        print("5. Удалить контакт")
        print("6. Выход")
        choice = input("Выберите действие:")
        if choice == "1":
            add_contact()
        elif choice == "2":
            show_contacts()
        elif choice == "3":
            find_contact()
        elif choice == "4":
            edit_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("До свидания")
            break
        else:
            print("Неверный выбор, попробуйте снова")

main()
