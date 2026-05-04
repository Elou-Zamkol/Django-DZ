from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from news.models import Category, Article


class Command(BaseCommand):
    help = 'Initialize demo data for the site'

    def handle(self, *args, **options):
        self.stdout.write('Creating demo data...')

        # Create demo users
        users_data = [
            {'username': 'admin', 'email': 'admin@habr.local', 'password': 'admin123', 'is_staff': True, 'is_superuser': True},
            {'username': 'developer_ivan', 'email': 'ivan@example.com', 'password': 'demo123'},
            {'username': 'designer_maria', 'email': 'maria@example.com', 'password': 'demo123'},
            {'username': 'tech_guru', 'email': 'guru@example.com', 'password': 'demo123'},
            {'username': 'junior_dev', 'email': 'junior@example.com', 'password': 'demo123'},
        ]

        users = {}
        for user_data in users_data:
            username = user_data['username']
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': user_data['email'],
                    'is_staff': user_data.get('is_staff', False),
                    'is_superuser': user_data.get('is_superuser', False),
                }
            )
            if created:
                user.set_password(user_data['password'])
                user.save()
                self.stdout.write(f'  Created user: {username}')
            else:
                self.stdout.write(f'  User exists: {username}')
            users[username] = user

        # Create categories
        categories_data = [
            {'name': 'Программирование', 'slug': 'programming', 'color': '#28a745'},
            {'name': 'Дизайн', 'slug': 'design', 'color': '#e83e8c'},
            {'name': 'DevOps', 'slug': 'devops', 'color': '#6f42c1'},
            {'name': 'AI/ML', 'slug': 'ai-ml', 'color': '#fd7e14'},
            {'name': 'Web-разработка', 'slug': 'webdev', 'color': '#0dcaf0'},
            {'name': 'Мобильная разработка', 'slug': 'mobile', 'color': '#6610f2'},
            {'name': 'Базы данных', 'slug': 'databases', 'color': '#dc3545'},
            {'name': 'Карьера', 'slug': 'career', 'color': '#20c997'},
        ]

        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={'name': cat_data['name'], 'color': cat_data['color']}
            )
            if created:
                self.stdout.write(f'  Created category: {cat.name}')
            else:
                self.stdout.write(f'  Category exists: {cat.name}')
            categories[cat_data['slug']] = cat

        # Create demo articles
        articles_data = [
            {
                'title': 'Python 3.13: что нового и почему это важно',
                'slug': 'python-3-13-whats-new',
                'author': 'tech_guru',
                'category': 'programming',
                'preview_text': 'В новой версии Python появились значительные улучшения производительности, новый интерпретатор и экспериментальная поддержка JIT-компиляции. Разбираем главные новшества.',
                'content': '''Python 3.13 вышел с множеством интересных нововведений, которые делают язык еще быстрее и удобнее.

## Главные новшества

### 1. Улучшенная производительность

Новый интерпретатор показывает прирост скорости на 5-15% в зависимости от задачи. Это достигается за счёт оптимизаций внутренних структур данных и улучшенного кэширования.

### 2. Экспериментальная JIT-компиляция

Впервые в CPython появляется JIT (Just-In-Time) компилятор. Пока это экспериментальная функция, но она обещает значительный прирост производительности для вычислительно интенсивных задач.

### 3. Улучшенные сообщения об ошибках

Tracebacks стали еще понятнее, а сообщения об ошибках теперь предлагают возможные исправления для частых ошибок.

## Заключение

Python продолжает развиваться, сохраняя баланс между простотой и производительностью. Переход на 3.13 рекомендуется всем проектам, особенно тем, кто столкнулся с ограничениями GIL.''',
                'likes': 245,
                'dislikes': 12,
            },
            {
                'title': 'Создаем современный UI с Figma: полное руководство',
                'slug': 'modern-ui-figma-guide',
                'author': 'designer_maria',
                'category': 'design',
                'preview_text': 'Figma стала стандартом де-факто для дизайна интерфейсов. В этой статье разбираем продвинутые техники работы с автолейаутом, компонентами и прототипированием.',
                'content': '''Figma revolutionized the way we design interfaces. Let\'s explore advanced techniques that will level up your design workflow.

## Auto Layout мастерство

Автолейаут в Figma — это мощный инструмент для создания адаптивных интерфейсов. Основные принципы:

- Используйте nested auto layout для сложных структур
- Настраивайте padding и spacing через токены
- Применяйте constraints вместе с auto layout

## Компоненты и варианты

Создание библиотеки компонентов:

1. Определите базовые токены (цвета, типографика)
2. Создайте атомарные компоненты
3. Соберите молекулы и организмы
4. Документируйте использование

## Прототипирование

Интерактивные прототипы позволяют тестировать UX до разработки:

- Smart animate для плавных переходов
- Overlay для модальных окон
- Scrollable areas для длинных списков

## Советы от профи

Работайте с design tokens, используйте плагины типа Unsplash, Content Reel и Fig3D для ускорения работы.''',
                'likes': 189,
                'dislikes': 8,
            },
            {
                'title': 'Docker для начинающих: от нуля до продакшена',
                'slug': 'docker-beginners-guide',
                'author': 'developer_ivan',
                'category': 'devops',
                'preview_text': 'Контейнеризация изменила подход к развертыванию приложений. Изучаем Docker с основ и до реальных сценариев использования.',
                'content': '''Docker стал неотъемлемой частью современной разработки. Этот гайд поможет освоить контейнеризацию с нуля.

## Что такое контейнеры?

Контейнер — это изолированная среда выполнения, включающая всё необходимое для работы приложения: код, runtime, библиотеки и настройки.

## Основные команды

```bash
# Сборка образа
docker build -t myapp:latest .

# Запуск контейнера
docker run -d -p 8080:80 myapp:latest

# Просмотр логов
docker logs -f container_id

# Остановка
docker stop container_id
```

## Dockerfile best practices

1. Используйте многоэтапные сборки
2. Минимизируйте размер образа (alpine базы)
3. Не храните секреты в образе
4. Используйте .dockerignore

## Docker Compose

Для мультиконтейнерных приложений:

```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: myapp
```

## Продакшен готовность

- Настройте health checks
- Используйте orchestration (Kubernetes/Swarm)
- Мониторьте ресурсы
- Автоматизируйте CI/CD''',
                'likes': 312,
                'dislikes': 23,
            },
            {
                'title': 'React 19: Новый парадигм разработки компонентов',
                'slug': 'react-19-new-paradigm',
                'author': 'developer_ivan',
                'category': 'webdev',
                'preview_text': 'React 19 приносит революционные изменения: Server Components, Actions, и новый подход к управлению состоянием. Разбираем на практике.',
                'content': '''React 19 — это значительный шаг в эволюции библиотеки. Разберём ключевые нововведения и как их применять.

## Server Components

React Server Components позволяют рендерить компоненты на сервере, уменьшая размер клиентского бандла:

```jsx
// Этот компонент выполняется только на сервере
async function BlogPosts() {
  const posts = await db.posts.findAll();
  return (
    <div>
      {posts.map(post => <PostCard key={post.id} post={post} />)}
    </div>
  );
}
```

## Actions

Новый способ работы с формами и мутациями:

```jsx
function UpdateName() {
  const [updateName, isPending] = useActionState(
    async (prevState, formData) => {
      await updateUserName(formData.get("name"));
      return "Name updated!";
    },
    null
  );

  return (
    <form action={updateName}>
      <input name="name" />
      <button disabled={isPending}>Update</button>
    </form>
  );
}
```

## use() Hook

Новый хук для чтения ресурсов:

```jsx
function Comments({ commentsPromise }) {
  const comments = use(commentsPromise);
  return comments.map(comment => <p key={comment.id}>{comment.text}</p>);
}
```

## Миграция с 18 на 19

1. Обновите зависимости
2. Постепенно внедряйте Server Components
3. Замените useEffect на Actions где возможно
4. Тестируйте производительность''',
                'likes': 178,
                'dislikes': 15,
            },
            {
                'title': 'PostgreSQL vs MongoDB: что выбрать в 2024?',
                'slug': 'postgres-vs-mongodb-2024',
                'author': 'tech_guru',
                'category': 'databases',
                'preview_text': 'Реляционные и документные базы данных продолжают соревноваться. Анализируем сильные стороны каждой технологии для разных сценариев.',
                'content': '''Выбор базы данных — критическое решение для любого проекта. Сравниваем два лидера: PostgreSQL и MongoDB.

## PostgreSQL: мощь SQL

### Преимущества:
- ACID транзакции
- Сложные запросы с JOIN
- JSONB для полудокументного подхода
- Отличная производительность на чтение
- Зрелая экосистема

### Когда использовать:
- Финансовые приложения
- Сложные отчёты
- Нужна целостность данных
- Типичные CRUD приложения

## MongoDB: гибкость NoSQL

### Преимущества:
- Гибкая схема
- Горизонтальное масштабирование
- Быстрая разработка
- Отлично подходит для прототипов
- Встроенный шардинг

### Когда использовать:
- Быстро меняющиеся требования
- Big Data
- Content management
- Real-time analytics

## Гибридный подход

Многие проекты используют обе БД:
- PostgreSQL для транзакционных данных
- MongoDB для логов и аналитики

## Вывод

Для большинства проектов в 2024 году рекомендую PostgreSQL как основную БД благодаря его универсальности и поддержке JSONB.''',
                'likes': 156,
                'dislikes': 31,
            },
            {
                'title': 'Как я получил оффер от FAANG: опыт собеседований',
                'slug': 'faang-interview-experience',
                'author': 'developer_ivan',
                'category': 'career',
                'preview_text': 'Собеседования в крупные технологические компании — это марафон, а не спринт. Делюсь опытом подготовки и прохождения интервью.',
                'content': '''Прошел через собеседования в Google, получил оффер. Вот что я узнал о процессе.

## Этапы интервью

1. **HR Screening** (30 мин)
   - Проверка базовой информации
   - Ожидания по зарплате
   - Таймлайн переезда

2. **Phone Screen** (45 мин)
   - 1-2 алгоритмические задачи
   - Live coding в Google Docs
   - Обсуждение прошлого опыта

3. **Onsite / Virtual Onsite** (5 часов)
   - 4 алгоритмических интервью
   - 1 системный дизайн
   - 1 behavioral

## Подготовка к алгоритмам

Ресурсы:
- LeetCode (300+ задач)
- "Cracking the Coding Interview"
- Educative.io Grokking courses

Фокус на:
- Arrays & Hashing
- Two Pointers
- Sliding Window
- BFS/DFS
- Dynamic Programming

## Системный дизайн

Практикуйтесь с:
- Designing Data-Intensive Applications (книга)
- System Design Primer (GitHub)
- mock interviews с друзьями

## Behavioral

Используйте STAR метод:
- Situation
- Task
- Action
- Result

## Советы

1. Говорите вслух
2. Проверяйте крайние случаи
3. Не молчите больше минуты
4. Готовьте вопросы для интервьюеров''',
                'likes': 567,
                'dislikes': 45,
            },
            {
                'title': 'Flutter 3.24: кроссплатформа будущего',
                'slug': 'flutter-3-24-future',
                'author': 'junior_dev',
                'category': 'mobile',
                'preview_text': 'Flutter продолжает покорять мобильную разработку. Обзор новых возможностей и почему стоит выбрать Flutter для следующего проекта.',
                'content': '''Flutter 3.24 приносит долгожданные улучшения. Давайте разберём, почему Flutter остаётся лучшим выбором для кроссплатформенной разработки.

## Что нового

### Impeller по умолчанию

Новый рендерер Impeller теперь используется на iOS по умолчанию:
- Плавная 120 FPS анимация
- Предсказуемая производительность
- Меньше jank

### WebAssembly

Flutter web теперь компилируется в Wasm для нативной скорости.

### Native assets

Улучшенная работа с нативными ресурсами и библиотеками.

## Почему Flutter?

### Единая кодовая база

Один код для:
- iOS
- Android
- Web
- Desktop (Windows, macOS, Linux)

### Hot Reload

Мгновенное обновление UI при изменении кода — экономит часы разработки.

### Rich ecosystem

- 25,000+ пакетов на pub.dev
- Отличная документация
- Активное комьюнити

## Архитектура Flutter-приложения

```
lib/
├── main.dart
├── app.dart
├── features/
│   ├── auth/
│   ├── home/
│   └── profile/
├── core/
│   ├── constants/
│   ├── utils/
│   └── widgets/
└── data/
    ├── models/
    ├── repositories/
    └── services/
```

## State Management

Популярные решения:
- Riverpod (рекомендуется)
- Bloc
- GetX
- Provider

## Заключение

Flutter — отличный выбор для стартапов и enterprise, где нужна быстрая разработка без потери качества.''',
                'likes': 89,
                'dislikes': 7,
            },
            {
                'title': 'Машинное обучение без математики: AutoML обзор',
                'slug': 'automl-no-math',
                'author': 'designer_maria',
                'category': 'ai-ml',
                'preview_text': 'AutoML делает машинное обучение доступным каждому. Обзор инструментов: от Google AutoML до open-source альтернатив.',
                'content': '''Думаете, ML требует PhD в математике? AutoML меняет правила игры, позволяя создавать модели без глубоких знаний.

## Что такое AutoML?

Automated Machine Learning автоматизирует:
- Подготовку данных
- Выбор модели
- Настройку гиперпараметров
- Feature engineering

## Платформы

### Google AutoML

- Загрузите данные
- Выберите тип задачи (классификация, детекция и т.д.)
- Получите API endpoint

Цена: от $3/час обучения

### H2O.ai

Open-source платформа с enterprise поддержкой:
- Driverless AI для бизнеса
- H2O-3 open-source
- Отличная документация

### Auto-sklearn

Для Python разработчиков:

```python
from autosklearn.classification import AutoSklearnClassifier

automl = AutoSklearnClassifier(time_left_for_this_task=300)
automl.fit(X_train, y_train)
predictions = automl.predict(X_test)
```

### Ludwig (Uber)

Декларативный ML:

```yaml
input_features:
  - name: text
    type: text
output_features:
  - name: sentiment
    type: category
```

## Практический пример

Классификация отзывов:
1. Собрали 1000 отзывов
2. Загрузили в Google AutoML Natural Language
3. Обучение заняло 30 минут
4. Точность: 94%

## Ограничения

AutoML хорош для:
- Стандартных задач
- Быстрых прототипов
- Baseline моделей

Но не заменяет экспертов для:
- Сложных архитектур
- Research задач
- Edge cases

## Заключение

AutoML democratizes machine learning. Начните с простых задач, а для сложных — привлекайте ML-инженеров.''',
                'likes': 234,
                'dislikes': 19,
            },
        ]

        for article_data in articles_data:
            article, created = Article.objects.get_or_create(
                slug=article_data['slug'],
                defaults={
                    'title': article_data['title'],
                    'author': users[article_data['author']],
                    'category': categories[article_data['category']],
                    'preview_text': article_data['preview_text'],
                    'content': article_data['content'],
                    'likes': article_data['likes'],
                    'dislikes': article_data['dislikes'],
                    'is_published': True,
                }
            )
            if created:
                self.stdout.write(f'  Created article: {article.title}')
            else:
                self.stdout.write(f'  Article exists: {article.title}')

        self.stdout.write(self.style.SUCCESS('\nDemo data initialized successfully!'))
        self.stdout.write('Users: admin/admin123, others: demo123')
