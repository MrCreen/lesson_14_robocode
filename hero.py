def get_hero() -> tuple[str, str]:
    # """Запитує ім'я героя та його роль/клас.
    # Повертає кортеж із двох рядків: (ім'я, роль).
    # """
    # # TODO: Запитати ім'я героя через input()
    # name = "Безіменний"

    # # TODO: Запропонувати обрати роль (наприклад: лицар, хакер, маг)
    # role = "мандрівник"
    name = input("Enter name: ").strip()

    options = ["лицар", "хакер", "маг"]
    for index, option in enumerate(options):
        print(index + 1, ". ", option)

    role = None
    while True:
        try:
            select = int(input("Select Role: "))
            if 1 <= select <= len(options):
                break
            print("select role from 1 to", len(options))
        except Exception:
            print("enter a number")

    for index, option in enumerate(options):
        if select == index + 1:
            role = option
            # print("Role=", role)
            break

    return name, role

# Перевірка роботи файлу окремо: запускай `python hero.py`
if __name__ == "__main__":
    print("Тест hero.py:", get_hero())