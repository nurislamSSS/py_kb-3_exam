def add_hall(halls):
    print("\n=== добавление кинозала ===")

    name = input("введите название кинозала: ").strip()

    if not name:
        print("ошибка: название не может быть пустым.")
        return

    rows = input("введите количество рядов: ")
    seats = input("введите количество мест в ряду: ")

    if not rows.isdigit() or int(rows) <= 0:
        print("ошибка: количество рядов должно быть положительным числом.")
        return

    if not seats.isdigit() or int(seats) <= 0:
        print("ошибка: количество мест должно быть положительным числом.")
        return

    hall_id = 1

    for hall in halls:
        if hall["id"] >= hall_id:
            hall_id = hall["id"] + 1

    hall = {
        "id": hall_id,
        "name": name,
        "rows": int(rows),
        "seats_per_row": int(seats)
    }

    halls.append(hall)

    print("кинозал успешно добавлен!")


def show_halls(halls):
    print("\n=== список кинозалов ===")

    if not halls:
        print("список кинозалов пуст.")
        return

    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]

        print(
            f"ID: {hall['id']} | "
            f"Название: {hall['name']} | "
            f"Рядов: {hall['rows']} | "
            f"Мест в ряду: {hall['seats_per_row']} | "
            f"Вместимость: {capacity}"
        )