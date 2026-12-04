#### FR-CITY-900 — Відображення середньої оцінки спільноти та кількості оцінок на сторінці міста

The system MUST display the community average rating and the total number of ratings on the city page.

- Пріоритет: Must; реліз: MVP
- Пов'язані правила: BR-009
- Обґрунтування: Користувачам необхідно бачити агреговану оцінку спільноти та популярність міста серед інших мандрівників для прийняття рішень про поїздки.

**Критерії приймання**
- Given a city has user ratings, When the user opens the city page, Then the system displays the community average rating with two decimals and the total number of ratings.
- Given a city has no user ratings, When the user opens the city page, Then the system displays a placeholder indicating no ratings yet and zero total ratings.
- Given a user adds a new rating to a city, When the user views the city page, Then the community average rating and the number of ratings are updated immediately.

**Припущення**
- Формат відображення середньої оцінки з двома знаками після коми відповідає бізнес-правилу BR-009.

**Узгодженість з бізнес-правилами: 5/5**

**Тестування (тестованість 5/5)**
- Given a city has user ratings, When the user opens the city page, Then the system displays the community average rating with two decimals and the total number of ratings.
- Given a city has no user ratings, When the user opens the city page, Then the system displays a placeholder indicating no ratings yet and zero total ratings.
- Given a user adds a new rating to a city, When the user views the city page, Then the community average rating and the number of ratings are updated immediately.

**Рішення**
APPROVE після 1 чернеток (причина зупинки: approved).

Подальші випадки для беклогу:
- Рекомендується додати критерії приймання для перевірки граничних значень оцінок (1.00 та 5.00).
- Рекомендується додати критерії приймання для обробки помилок завантаження даних.
- Рекомендується перевірити доступність відображення для неавторизованих користувачів.