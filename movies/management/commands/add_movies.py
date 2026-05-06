from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from movies.models import Movie


class Command(BaseCommand):
    help = 'Add sample movies to database'

    def handle(self, *args, **kwargs):
        # Create sample users if not exists
        users_data = [
            {'username': 'demo', 'email': 'demo@example.com', 'password': 'demo123'},
            {'username': 'alex', 'email': 'alex@example.com', 'password': 'alex123'},
            {'username': 'maria', 'email': 'maria@example.com', 'password': 'maria123'},
            {'username': 'john', 'email': 'john@example.com', 'password': 'john123'},
        ]
        
        created_users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={'email': user_data['email']}
            )
            if created:
                user.set_password(user_data['password'])
                user.save()
                created_users.append(f"{user_data['username']}/{user_data['password']}")
                self.stdout.write(self.style.SUCCESS(f"Created user: {user_data['username']} / {user_data['password']}"))
        
        if not created_users:
            self.stdout.write(self.style.SUCCESS('Users already exist'))

        # Sample movies data
        movies_data = [
            # Хочу посмотреть
            {'title': 'Дюна: Часть вторая', 'genre': 'Фантастика', 'year': 2024, 'status': 'want_to_watch', 'rating': None},
            {'title': 'Гладиатор 2', 'genre': 'Экшн', 'year': 2024, 'status': 'want_to_watch', 'rating': None},
            {'title': 'Джокер: Безумие на двоих', 'genre': 'Драма', 'year': 2024, 'status': 'want_to_watch', 'rating': None},
            {'title': 'Дэдпул и Росомаха', 'genre': 'Комедия', 'year': 2024, 'status': 'want_to_watch', 'rating': None},
            {'title': 'Вонка', 'genre': 'Мюзикл', 'year': 2023, 'status': 'want_to_watch', 'rating': None},
            
            # Смотрю
            {'title': 'Игра в кальмара', 'genre': 'Триллер', 'year': 2024, 'status': 'watching', 'rating': 8},
            {'title': 'Звездные войны: Аколит', 'genre': 'Фантастика', 'year': 2024, 'status': 'watching', 'rating': 7},
            
            # Посмотрел - высокий рейтинг
            {'title': 'Оппенгеймер', 'genre': 'Драма', 'year': 2023, 'status': 'watched', 'rating': 10},
            {'title': 'Барби', 'genre': 'Комедия', 'year': 2023, 'status': 'watched', 'rating': 9},
            {'title': 'Бойцовский клуб', 'genre': 'Драма', 'year': 1999, 'status': 'watched', 'rating': 10},
            {'title': 'Начало', 'genre': 'Фантастика', 'year': 2010, 'status': 'watched', 'rating': 9},
            {'title': 'Темный рыцарь', 'genre': 'Экшн', 'year': 2008, 'status': 'watched', 'rating': 10},
            {'title': 'Криминальное чтиво', 'genre': 'Криминал', 'year': 1994, 'status': 'watched', 'rating': 9},
            {'title': 'Форрест Гамп', 'genre': 'Драма', 'year': 1994, 'status': 'watched', 'rating': 9},
            {'title': 'Матрица', 'genre': 'Фантастика', 'year': 1999, 'status': 'watched', 'rating': 9},
            
            # Посмотрел - средний рейтинг
            {'title': 'Миссия невыполнима 7', 'genre': 'Экшн', 'year': 2023, 'status': 'watched', 'rating': 7},
            {'title': 'Индиана Джонс 5', 'genre': 'Приключения', 'year': 2023, 'status': 'watched', 'rating': 6},
            {'title': 'Флэш', 'genre': 'Супергерои', 'year': 2023, 'status': 'watched', 'rating': 6},
            {'title': 'Стражи галактики 3', 'genre': 'Комедия', 'year': 2023, 'status': 'watched', 'rating': 8},
            {'title': 'Человек-паук: Через вселенные 2', 'genre': 'Мультфильм', 'year': 2023, 'status': 'watched', 'rating': 9},
            
            # Разные жанры
            {'title': 'Челюсти', 'genre': 'Ужасы', 'year': 1975, 'status': 'watched', 'rating': 8},
            {'title': 'Изгоняющий дьявола', 'genre': 'Ужасы', 'year': 1973, 'status': 'want_to_watch', 'rating': None},
            {'title': 'Психо', 'genre': 'Триллер', 'year': 1960, 'status': 'watched', 'rating': 9},
            {'title': 'Семь', 'genre': 'Детектив', 'year': 1995, 'status': 'watched', 'rating': 9},
            {'title': 'Молчание ягнят', 'genre': 'Триллер', 'year': 1991, 'status': 'watched', 'rating': 8},
            {'title': 'Завтрак у Тиффани', 'genre': 'Романтика', 'year': 1961, 'status': 'watched', 'rating': 8},
            {'title': 'Титаник', 'genre': 'Романтика', 'year': 1997, 'status': 'watched', 'rating': 7},
            {'title': 'Парк Юрского периода', 'genre': 'Приключения', 'year': 1993, 'status': 'watched', 'rating': 8},
            {'title': 'Назад в будущее', 'genre': 'Фантастика', 'year': 1985, 'status': 'watched', 'rating': 9},
            {'title': 'Призрачная башня', 'genre': 'Вестерн', 'year': 2017, 'status': 'watched', 'rating': 6},
        ]

        # Add movies for each user
        all_users = User.objects.filter(username__in=['demo', 'alex', 'maria', 'john'])
        total_added = 0
        
        for user in all_users:
            # Different movies for each user
            if user.username == 'demo':
                user_movies = movies_data
            elif user.username == 'alex':
                user_movies = [
                    {'title': 'Мстители: Финал', 'genre': 'Супергерои', 'year': 2019, 'status': 'watched', 'rating': 9},
                    {'title': 'Джокер', 'genre': 'Драма', 'year': 2019, 'status': 'watched', 'rating': 10},
                    {'title': '1917', 'genre': 'Военный', 'year': 2019, 'status': 'watched', 'rating': 8},
                    {'title': 'Паразиты', 'genre': 'Триллер', 'year': 2019, 'status': 'watched', 'rating': 9},
                    {'title': 'Ford против Ferrari', 'genre': 'Драма', 'year': 2019, 'status': 'watching', 'rating': None},
                    {'title': 'Человек-паук: Нет пути домой', 'genre': 'Супергерои', 'year': 2021, 'status': 'want_to_watch', 'rating': None},
                    {'title': 'Дюна', 'genre': 'Фантастика', 'year': 2021, 'status': 'watched', 'rating': 8},
                    {'title': 'Бонг Джун Хо', 'genre': 'Драма', 'year': 2023, 'status': 'want_to_watch', 'rating': None},
                ]
            elif user.username == 'maria':
                user_movies = [
                    {'title': 'La La Land', 'genre': 'Мюзикл', 'year': 2016, 'status': 'watched', 'rating': 10},
                    {'title': 'Великий Гэтсби', 'genre': 'Драма', 'year': 2013, 'status': 'watched', 'rating': 8},
                    {'title': 'Отель Гранд Будапешт', 'genre': 'Комедия', 'year': 2014, 'status': 'watched', 'rating': 9},
                    {'title': 'Лунный свет', 'genre': 'Драма', 'year': 2016, 'status': 'watched', 'rating': 8},
                    {'title': 'Фаворитка', 'genre': 'Драма', 'year': 2018, 'status': 'watched', 'rating': 7},
                    {'title': 'Маленькие женщины', 'genre': 'Драма', 'year': 2019, 'status': 'watching', 'rating': None},
                    {'title': 'Душа', 'genre': 'Мультфильм', 'year': 2020, 'status': 'watched', 'rating': 9},
                    {'title': 'Энканто', 'genre': 'Мультфильм', 'year': 2021, 'status': 'want_to_watch', 'rating': None},
                ]
            else:  # john
                user_movies = [
                    {'title': 'Крестный отец', 'genre': 'Криминал', 'year': 1972, 'status': 'watched', 'rating': 10},
                    {'title': 'Крестный отец 2', 'genre': 'Криминал', 'year': 1974, 'status': 'watched', 'rating': 10},
                    {'title': 'Славные парни', 'genre': 'Криминал', 'year': 1990, 'status': 'watched', 'rating': 9},
                    {'title': 'Казино', 'genre': 'Криминал', 'year': 1995, 'status': 'watched', 'rating': 8},
                    {'title': 'Волк с Уолл-стрит', 'genre': 'Комедия', 'year': 2013, 'status': 'watched', 'rating': 8},
                    {'title': 'Ирландец', 'genre': 'Криминал', 'year': 2019, 'status': 'watching', 'rating': None},
                    {'title': 'Авиатор', 'genre': 'Драма', 'year': 2004, 'status': 'watched', 'rating': 7},
                    {'title': 'Забытый остров', 'genre': 'Триллер', 'year': 2010, 'status': 'want_to_watch', 'rating': None},
                ]
            
            added = 0
            for movie_data in user_movies:
                movie, created = Movie.objects.get_or_create(
                    title=movie_data['title'],
                    user=user,
                    defaults=movie_data
                )
                if created:
                    added += 1
                    total_added += 1
            
            if added > 0:
                self.stdout.write(self.style.SUCCESS(f'Added {added} movies for {user.username}'))

        self.stdout.write(self.style.SUCCESS(f'\nTotal added: {total_added} movies'))
        self.stdout.write(self.style.SUCCESS('\nDemo credentials:'))
        self.stdout.write('  demo / demo123')
        self.stdout.write('  alex / alex123')
        self.stdout.write('  maria / maria123')
        self.stdout.write('  john / john123')
