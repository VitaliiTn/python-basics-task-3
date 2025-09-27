import pytest
from main import evaluate_grade

def test_high_score_with_extra_credit():
    """Тест: Високий бал з extra_credit (B -> A)"""
    result = evaluate_grade(85.0, 80.0, True)
    assert result[0] == 'A'  # Літерна оцінка
    assert result[1] == True  # Пройшов курс
    assert result[2] == 'Excellent work!'  # Коментар

def test_low_attendance_failure():
    """Тест: Провал через низьку відвідуваність"""
    result = evaluate_grade(75.0, 70.0, False)
    assert result[0] == 'F'  # Літерна оцінка
    assert result[1] == False  # Не пройшов курс
    assert result[2] == 'Failed - low attendance'  # Коментар

def test_d_grade_upgrade_with_high_attendance():
    """Тест: Підвищення D до C через високу відвідуваність"""
    result = evaluate_grade(65.0, 95.0, False)
    assert result[0] == 'C'  # Літерна оцінка
    assert result[1] == True  # Пройшов курс
    assert result[2] == 'Satisfactory'  # Коментар

def test_regular_a_grade():
    """Тест: Звичайна оцінка A без додаткових умов"""
    result = evaluate_grade(95.0, 85.0, False)
    assert result[0] == 'A'  # Літерна оцінка
    assert result[1] == True  # Пройшов курс
    assert result[2] == 'Excellent work!'  # Коментар

def test_failure_low_score():
    """Тест: Провал через низький бал"""
    result = evaluate_grade(45.0, 85.0, False)
    assert result[0] == 'F'  # Літерна оцінка
    assert result[1] == False  # Не пройшов курс
    assert result[2] == 'Failed - low score'  # Коментар

def test_regular_b_grade():
    """Тест: Звичайна оцінка B без extra_credit"""
    result = evaluate_grade(85.0, 80.0, False)
    assert result[0] == 'B'  # Літерна оцінка
    assert result[1] == True  # Пройшов курс
    assert result[2] == 'Good job!'  # Коментар

def test_regular_c_grade():
    """Тест: Звичайна оцінка C"""
    result = evaluate_grade(75.0, 80.0, False)
    assert result[0] == 'C'  # Літерна оцінка
    assert result[1] == True  # Пройшов курс
    assert result[2] == 'Satisfactory'  # Коментар

def test_regular_d_grade():
    """Тест: Звичайна оцінка D без підвищення"""
    result = evaluate_grade(65.0, 80.0, False)
    assert result[0] == 'D'  # Літерна оцінка
    assert result[1] == True  # Пройшов курс
    assert result[2] == 'Needs improvement'  # Коментар

def test_boundary_cases():
    """Тест: Граничні випадки балів"""
    # Точно 90 балів - має бути A
    result = evaluate_grade(90.0, 85.0, False)
    assert result[0] == 'A'
    
    # Точно 80 балів - має бути B
    result = evaluate_grade(80.0, 85.0, False)
    assert result[0] == 'B'
    
    # Точно 70 балів - має бути C
    result = evaluate_grade(70.0, 85.0, False)
    assert result[0] == 'C'
    
    # Точно 60 балів - має бути D
    result = evaluate_grade(60.0, 85.0, False)
    assert result[0] == 'D'

def test_attendance_boundary():
    """Тест: Граничні випадки відвідуваності"""
    # Точно 75% відвідуваності - не має бути провалом
    result = evaluate_grade(85.0, 75.0, False)
    assert result[0] == 'B'
    assert result[1] == True
    
    # 74.9% відвідуваності - має бути провалом
    result = evaluate_grade(85.0, 74.9, False)
    assert result[0] == 'F'
    assert result[1] == False
    assert result[2] == 'Failed - low attendance'
    
    # Точно 90% відвідуваності з D - має підвищитися до C
    result = evaluate_grade(65.0, 90.0, False)
    assert result[0] == 'C'