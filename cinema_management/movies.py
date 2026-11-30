
def add_movie(movies):
    print("\n=== добавление фильма ===")

    title = input("введите название фильма: ").strip()

    if not title:
        print("ошибка: название не может быть пустым.")
        return

    genre = input("введите жанр фильма: ").strip()

    duration = input("введите продолжительность фильма (минуты): ")

    if not duration.isdigit() or int(duration) <= 0:
        print("ошибка: продолжительность должна быть положительным числом.")
        return

    movie_id = 1

    for movie in movies:
        if movie["id"] >= movie_id:
            movie_id = movie["id"] + 1

    movie = {
        "id": movie_id,
        "title": title,
        "genre": genre,
        "duration": int(duration)
    }

    movies.append(movie)

    print("фильм успешно добавлен!")


def show_movies(movies):
    print("\n=== список фильмов ===")

    if not movies:
        print("список фильмов пуст.")
        return

    for movie in movies:
        print(
            f"ID: {movie['id']} | "
            f"Название: {movie['title']} | "
            f"Жанр: {movie['genre']} | "
            f"Продолжительность: {movie['duration']} мин."
        )