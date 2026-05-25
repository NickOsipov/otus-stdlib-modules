"""
Скрипт для загрузки данных
"""

with open("data/test.txt", "r") as f:
    data = f.read()

print(f"Загруженные данные:\n{data}")
