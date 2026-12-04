#### FR-VIS-900 — Додавання візиту з точністю до року

The system MAY allow a user to add a past visit specifying only the year without an exact date.

- Пріоритет: Should; реліз: R2
- Пов'язані правила: BR-002, BR-003, BR-012
- Обґрунтування: Users often remember only the year of an old visit, so allowing year-only precision improves UX and encourages logging past travels.

**Критерії приймання**
- Given the user is on the add visit form, When the user selects only the year for a past visit and submits, Then the visit is saved successfully with year-only precision.
- Given a visit with year-only precision, When the user views the visit details, Then only the year is displayed as the visit date.
- Given the user attempts to add a visit with a future year only, When the user submits the form, Then the system rejects the entry with a validation error.
- Given the user views time-based statistics, When calculated, Then the visits with year-only precision are excluded according to business rules.

**Припущення**
- Year-only precision is allowed only for visits before the current date and prior to registration when applicable.
- Time-based statistics engine explicitly ignores visits lacking month and day components.

**Узгодженість з бізнес-правилами: 5/5**

**Тестування (тестованість 4/5)**
- Given the user is on the add visit form, When the user selects only a past year like 2015 and submits, Then the visit is saved successfully with year-only precision.
- Given a visit with year-only precision set to 2015, When the user views the visit details, Then only the year 2015 is displayed as the visit date.
- Given the user attempts to add a visit with a future year like 2030 only, When the user submits the form, Then the system rejects the entry with a validation error.
- Given the user views time-based statistics containing visits with year-only precision, When calculated, Then these visits are excluded from the statistics according to business rules.

**Рішення**
APPROVE після 1 чернеток (причина зупинки: approved).

Подальші випадки для беклогу:
- Рекомендується додати тест-кейс для перевірки введення поточного року як граничного значення.
- Рекомендується додати тест-кейс на спробу введення порожнього значення замість року.
- Рекомендується додати тест-кейс для перевірки відображення візитів з точністю до року у списках та на мапі.