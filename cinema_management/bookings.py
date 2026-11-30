
def add_booking(bookings, sessions, halls):
    print("\n=== бронирование места ===")

    if not sessions:
        print("Сначала необходимо создать сеанс.")
        return

    print("\nдоступные сеансы:")
    for session in sessions:
        print(
            f"ID: {session['id']} | "
            f"Дата: {session['date']} | "
            f"Время: {session['time']} | "
            f"ID зала: {session['hall_id']}"
        )

    session_id = input("\nВведите ID сеанса: ")

    if not session_id.isdigit():
        print("Ошибка: ID должен быть числом.")
        return

    session_id = int(session_id)

    selected_session = None
    for session in sessions:
        if session["id"] == session_id:
            selected_session = session
            break

    if selected_session is None:
        print("Сеанс с таким ID не найден.")
        return

    selected_hall = None
    for hall in halls:
        if hall["id"] == selected_session["hall_id"]:
            selected_hall = hall
            break

    if selected_hall is None:
        print("Зал для этого сеанса не найден.")
        return

    customer_name = input("Введите имя клиента: ").strip()

    if not customer_name:
        print("Имя клиента не может быть пустым.")
        return

    row = input("Введите номер ряда: ")
    seat = input("Введите номер места: ")

    if not row.isdigit() or not seat.isdigit():
        print("Ошибка: ряд и место должны быть числами.")
        return

    row = int(row)
    seat = int(seat)

    if row < 1 or row > selected_hall["rows"]:
        print("Такого ряда в зале нет.")
        return

    if seat < 1 or seat > selected_hall["seats_per_row"]:
        print("Такого места в ряду нет.")
        return

    for booking in bookings:
        if (
            booking["session_id"] == session_id
            and booking["row"] == row
            and booking["seat"] == seat
        ):
            print("Это место уже забронировано.")
            return

    booking_id = max(
        [booking["id"] for booking in bookings],
        default=0
    ) + 1

    booking = {
        "id": booking_id,
        "session_id": session_id,
        "customer_name": customer_name,
        "row": row,
        "seat": seat
    }

    bookings.append(booking)

    print("Бронирование успешно создано!")
    print(f"Номер бронирования: {booking_id}")


def show_bookings(bookings, sessions):
    print("\n=== список бронирований ===")

    if not bookings:
        print("Список бронирований пуст.")
        return

    for booking in bookings:
        session_info = None

        for session in sessions:
            if session["id"] == booking["session_id"]:
                session_info = session
                break

        if session_info is None:
            continue

        print(
            f"ID бронирования: {booking['id']} | "
            f"Клиент: {booking['customer_name']} | "
            f"Фильм ID: {session_info['movie_id']} | "
            f"Дата: {session_info['date']} | "
            f"Время: {session_info['time']} | "
            f"Ряд: {booking['row']} | "
            f"Место: {booking['seat']}"
        )


def cancel_booking(bookings):
    print("\n=== отмена бронирования ===")

    if not bookings:
        print("Список бронирований пуст.")
        return

    print("\nсписок бронирований:")

    for booking in bookings:
        print(
            f"ID: {booking['id']} | "
            f"Клиент: {booking['customer_name']} | "
            f"Ряд: {booking['row']} | "
            f"Место: {booking['seat']}"
        )

    booking_id = input("\nВведите ID бронирования для отмены: ")

    if not booking_id.isdigit():
        print("Ошибка: ID должен быть числом.")
        return

    booking_id = int(booking_id)

    for booking in bookings:
        if booking["id"] == booking_id:
            bookings.remove(booking)
            print("Бронирование успешно отменено!")
            return

    print("Бронирование с таким ID не найдено.")
