#### FR-PRIV-900 — Приватність профілю

The system MUST allow users to make their profile private so that other users cannot see their visits and ratings.

- Пріоритет: Should; реліз: R2
- Пов'язані правила: BR-009, BR-013
- Обґрунтування: To ensure user privacy and control over personal travel data and ratings visibility.

**Критерії приймання**
- Given a user is on their profile settings page, When they toggle the private profile option on, Then their profile status becomes private.
- Given a user profile is private, When another user tries to view their visits, Then the visits are not displayed.
- Given a user profile is private, When another user tries to view their ratings, Then the ratings are not displayed.
- Given a user profile is private, When community ratings are calculated, Then the private user subjective ratings are still included in the mean.
- Given a user profile is private, When the owner views their own profile, Then all their visits and ratings are visible.

**Припущення**
- Community ratings calculation includes private profiles according to BR-009.

**Узгодженість з бізнес-правилами: 5/5**

**Тестування (тестованість 4/5)**
- Given a user is on their profile settings page, When they toggle the private profile option on, Then their profile status becomes private.
- Given a user profile is private, When another user tries to view their visits, Then the visits are not displayed.
- Given a user profile is private, When another user tries to view their ratings, Then the ratings are not displayed.
- Given a user profile is private, When community ratings are calculated, Then the private user subjective ratings are still included in the mean.
- Given a user profile is private, When the owner views their own profile, Then all their visits and ratings are visible.

**Рішення**
APPROVE після 1 чернеток (причина зупинки: approved).

Подальші випадки для беклогу:
- Рекомендовано додати тест-кейс для перевірки доступу до приватного профілю через прямий API запит без авторизації.
- Рекомендовано додати тест-кейс для перевірки впливу приватного профілю на публічні списки лідерів або рейтинги користувачів.