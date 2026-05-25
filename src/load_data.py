"""
Скрипт для загрузки данных
"""

from argparse import ArgumentParser

parser = ArgumentParser()

parser.add_argument("--data-path", type=str, help="Путь к файлу с данными")

args = parser.parse_args()
data_path = args.data_path

with open(data_path, "r") as f:
    data = f.read()

print(f"Загруженные данные:\n{data}")
