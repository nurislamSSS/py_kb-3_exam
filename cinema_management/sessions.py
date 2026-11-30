
def add_session(sessions, movies, halls):
    print("\n=== создание сеанса ===")

    if not movies:
        print("ошибка: сначала добавьте фильм.")
        return

    if not halls:
        print("ошибка: сначала добавьте кинозал.")
        return

    print("\nдоступные фильмы:")
    for movie in movies:
        print(f"ID: {movie['id']} | {movie['title']}")

    movie_id = input("введите ID фильма: ")

    if not movie_id.isdigit():
        print("ошибка: неправильный ID фильма.")
        return

    movie_id = int(movie_id)

    selected_movie = None

    for movie in movies:
        if movie["id"] == movie_id:
            selected_movie = movie
            break

    if selected_movie is None:
        print("ошибка: фильм не найден.")
        return

    print("\nдоступные кинозалы:")
    for hall in halls:
        print(f"ID: {hall['id']} | {hall['name']}")

    hall_id = input("введите ID кинозала: ")

    if not hall_id.isdigit():
        print("ошибка: неправильный ID кинозала.")
        return

    hall_id = int(hall_id)

    selected_hall = None

    for hall in halls:
        if hall["id"] == hall_id:
            selected_hall = hall
            break

    if selected_hall is None:
        print("ошибка: кинозал не найден.")
        return

    date = input("введите дату (ГГГГ-ММ-ДД): ").strip()

    if not date:
        print("ошибка: дата не может быть пустой.")
        return

    time = input("введите время (ЧЧ:ММ): ").strip()

    if not time:
        print("ошибка: время не может быть пустым.")
        return

    session_id = 1

    for session in sessions:
        if session["id"] >= session_id:
            session_id = session["id"] + 1

    session = {
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    }

    sessions.append(session)

    print("сеанс успешно создан!")




def show_sessions(sessions, movies, halls):
    print("\n=== расписание сеансов ===")

    if not sessions:
        print("список сеансов пуст.")
        return

    for session in sessions:
        movie_name = "Неизвестный фильм"
        hall_name = "Неизвестный зал"

        for movie in movies:
            if movie["id"] == session["movie_id"]:
                movie_name = movie["title"]
                break

        for hall in halls:
            if hall["id"] == session["hall_id"]:
                hall_name = hall["name"]
                break

        print(
            f"\nID сеанса: {session['id']}"
            f"\nФильм: {movie_name}"
            f"\nКинозал: {hall_name}"
            f"\nДата: {session['date']}"
            f"\nВремя: {session['time']}"
        )

