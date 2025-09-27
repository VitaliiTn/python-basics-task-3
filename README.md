# Завдання 3: Branch Statements у Python

## Опис завдання
Реалізуйте функцію `evaluate_grade`, яка демонструє роботу з умовними операторами (if/elif/else) у Python. Функція повинна визначати оцінку на основі бальної системи та перевіряти різні умови.

> **⚠️ ВАЖЛИВО**: Файл `main.py` містить лише шаблон функції з підказками. Вам потрібно самостійно реалізувати логіку функції згідно з вимогами нижче.

## Вхідні параметри
- `score` (float): Бал студента (від 0 до 100)
- `attendance` (float): Відсоток відвідуваності (від 0 до 100)
- `extra_credit` (bool): Чи має студент додаткові бали

## Повернене значення
Функція повертає кортеж (tuple) з трьох значень:
1. Літерна оцінка (str): 'A', 'B', 'C', 'D', або 'F'
2. Чи пройшов курс (bool): True якщо оцінка не 'F', False інакше
3. Коментар (str): Текстовий коментар про результат

## Логіка оцінювання
### Базова система оцінок:
- A: 90-100 балів
- B: 80-89 балів  
- C: 70-79 балів
- D: 60-69 балів
- F: 0-59 балів

### Додаткові умови:
1. Якщо відвідуваність менше 75% - автоматично 'F'
2. Якщо є extra_credit та базова оцінка 'B' - підвищується до 'A'
3. Якщо оцінка 'D' і відвідуваність >= 90% - підвищується до 'C'

### Коментарі:
- 'Excellent work!': для оцінки 'A'
- 'Good job!': для оцінки 'B'
- 'Satisfactory': для оцінки 'C'  
- 'Needs improvement': для оцінки 'D'
- 'Failed - low attendance': для провалу через відвідуваність
- 'Failed - low score': для провалу через низький бал

## Приклади використання
```python
result = evaluate_grade(85.0, 80.0, True)
print(result)  # Виведе: ('A', True, 'Excellent work!')

# Пояснення: базова оцінка 'B' (85 балів), але extra_credit підвищує до 'A'

result = evaluate_grade(75.0, 70.0, False)
print(result)  # Виведе: ('F', False, 'Failed - low attendance')

# Пояснення: відвідуваність 70% < 75%, тому автоматично 'F'

result = evaluate_grade(65.0, 95.0, False)
print(result)  # Виведе: ('C', True, 'Satisfactory')

# Пояснення: базова оцінка 'D' (65 балів), але відвідуваність 95% >= 90% підвищує до 'C'
```

## Тестові випадки
Функція тестується для різних сценаріів:
1. Високий бал з extra_credit: `evaluate_grade(85.0, 80.0, True)`
2. Низька відвідуваність: `evaluate_grade(75.0, 70.0, False)`
3. Підвищення D до C: `evaluate_grade(65.0, 95.0, False)`
4. Звичайна оцінка A: `evaluate_grade(95.0, 85.0, False)`
5. Провал через низький бал: `evaluate_grade(45.0, 85.0, False)`

## 🚀 Як розпочати роботу

1. **Клонуйте репозиторій** (або отримайте його через GitHub Classroom)
2. **Відкрийте файл `main.py`** - там ви побачите шаблон функції з TODO коментарями
3. **Прочитайте файл `STUDENT_HINTS.md`** для детальних підказок та прикладів
4. **Реалізуйте функцію** `evaluate_grade()` згідно з вимогами
5. **Тестуйте свій код** за допомогою команд нижче

## 🧪 Запуск тестів

### Встановлення залежностей:
```bash
pip install -r requirements.txt
```

### Локальне тестування:
```bash
# Запуск всіх тестів
python -m pytest test_main.py -v

# Запуск одного тесту
python -m pytest test_main.py::test_high_score_with_extra_credit -v

# Тестування вручну
python -c "from main import evaluate_grade; print(evaluate_grade(85.0, 80.0, True))"
```

### Windows (повний шлях):
```powershell
C:\Users\%USERNAME%\AppData\Local\Microsoft\WindowsApps\python3.exe -m pytest test_main.py -v
```

> **💡 Підказка**: Спочатку всі тести будуть провальними, поки ви не реалізуєте функцію!

## GitHub Classroom Autograding
Цей репозиторій повністю налаштований для автоматичного оцінювання через GitHub Classroom.

### 🤖 Автоматична перевірка
- При кожному `push` автоматично запускається GitHub Actions workflow
- Виконуються всі тести з `test_main.py`
- Результати відображаються в GitHub Classroom
- Максимальний бал: **100 балів** (10 балів за кожен тест)

### 📊 Система оцінювання
| Тест | Опис | Бали |
|------|------|------|
| Test 1 | Високий бал з extra_credit (B→A) | 10 |
| Test 2 | Провал через низьку відвідуваність | 10 |
| Test 3 | Підвищення D→C через високу відвідуваність | 10 |
| Test 4 | Звичайна оцінка A | 10 |
| Test 5 | Провал через низький бал | 10 |
| Test 6 | Звичайна оцінка B без extra_credit | 10 |
| Test 7 | Звичайна оцінка C | 10 |
| Test 8 | Звичайна оцінка D без підвищення | 10 |
| Test 9 | Граничні випадки для балів | 10 |
| Test 10 | Граничні випадки відвідуваності | 10 |

### 🚀 Workflow Status
[![GitHub Classroom Workflow](https://github.com/YOUR_USERNAME/YOUR_REPO/actions/workflows/autograding.yml/badge.svg)](https://github.com/YOUR_USERNAME/YOUR_REPO/actions/workflows/autograding.yml)

> **Примітка**: Замініть `YOUR_USERNAME/YOUR_REPO` на відповідні значення вашого репозиторію.