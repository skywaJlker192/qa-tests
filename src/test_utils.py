import sys
import os

# Добавляем текущую папку в путь поиска
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pytest
from utils import validate_email, calculate_age, parse_user_data


def test_validate_email_valid():
    """Email валидный"""
    assert validate_email("john@example.com") == True

def test_validate_email_no_at():
    """Email без @"""
    assert validate_email("johnexample.com") == False

def test_calculate_age_negative_year():
    assert calculate_age(2030) == None

def test_calculate_age_valid():
    result = calculate_age(1990)
    assert result == 35

def test_calculate_age_very_old():
    assert calculate_age(1800) == None
