# Приклади для допомоги студентам

## 🎯 Мета завдання
Ви маєте реалізувати функцію `evaluate_grade()` що демонструє використання умовних операторів (if/elif/else) у Python.

## 💡 Підказки для реалізації

### 1. Структура функції
```python
def evaluate_grade(score, attendance, extra_credit):
    # Ваша логіка тут
    return (grade, passed, comment)
```

### 2. Приклад перевірки відвідуваності
```python
if attendance < 75.0:
    return ('F', False, 'Failed - low attendance')
```

### 3. Приклад визначення базової оцінки
```python
if score >= 90:
    base_grade = 'A'
elif score >= 80:
    base_grade = 'B'
# продовжте для інших оцінок...
```

### 4. Приклад логіки підвищення оцінки
```python
final_grade = base_grade  # Починаємо з базової оцінки

if extra_credit and base_grade == 'B':
    final_grade = 'A'  # Підвищуємо B до A
```

### 5. Приклад визначення коментаря
```python
if final_grade == 'A':
    comment = 'Excellent work!'
elif final_grade == 'B':
    comment = 'Good job!'
# продовжте для інших оцінок...
```

## 🧪 Як тестувати ваш код

### Запуск одного тесту:
```bash
python -m pytest test_main.py::test_high_score_with_extra_credit -v
```

### Запуск всіх тестів:
```bash
python -m pytest test_main.py -v
```

### Тестування вручну:
```python
from main import evaluate_grade

# Приклад 1: Тест з extra_credit
result = evaluate_grade(85.0, 80.0, True)
print(result)  # Очікується: ('A', True, 'Excellent work!')

# Приклад 2: Тест з низькою відвідуваністю
result = evaluate_grade(75.0, 70.0, False) 
print(result)  # Очікується: ('F', False, 'Failed - low attendance')
```

## ✅ Поетапна перевірка

1. **Спочатку**: Реалізуйте базову логіку оцінок A/B/C/D/F
2. **Потім**: Додайте перевірку відвідуваності < 75%
3. **Далі**: Додайте логіку підвищення B→A з extra_credit
4. **Нарешті**: Додайте логіку підвищення D→C з високою відвідуваністю

## 🐛 Типові помилки

### Помилка 1: Забули return statement
```python
# ❌ Неправильно
def evaluate_grade(score, attendance, extra_credit):
    if attendance < 75:
        grade = 'F'  # Забули return!
    
# ✅ Правильно  
def evaluate_grade(score, attendance, extra_credit):
    if attendance < 75:
        return ('F', False, 'Failed - low attendance')
```

### Помилка 2: Неправильний порядок умов
```python
# ❌ Неправильно - спочатку перевіряємо відвідуваність!
if score >= 90:
    grade = 'A'
elif attendance < 75:
    return ('F', False, 'Failed - low attendance')

# ✅ Правильно
if attendance < 75:
    return ('F', False, 'Failed - low attendance')
if score >= 90:
    grade = 'A'
```

### Помилка 3: Забули про повернення кортежу
```python
# ❌ Неправильно
return 'A'

# ✅ Правильно
return ('A', True, 'Excellent work!')
```

## 🎉 Корисні ресурси

- [Python if/elif/else](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Boolean операції](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not)
- [Tuple в Python](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)

Удачі з реалізацією! 🚀