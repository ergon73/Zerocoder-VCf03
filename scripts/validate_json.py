import json
import sys
import pathlib


def validate(path: str) -> None:
    """Проверяет JSON на соответствие требованиям задания"""
    p = pathlib.Path(path)

    # Парсим JSON
    data = json.loads(p.read_text(encoding="utf-8"))

    # Проверяем структуру
    assert isinstance(data, dict), "Корень должен быть объектом"

    # Проверяем ключи
    required_keys = ["title", "steps", "notes"]
    for key in required_keys:
        assert key in data, f"Отсутствует ключ: {key}"

    # Проверяем типы
    assert isinstance(data["title"], str), "title должен быть строкой"
    assert isinstance(data["steps"], list), "steps должен быть списком"
    assert isinstance(data["notes"], list), "notes должен быть списком"

    # Проверяем содержимое
    for step in data["steps"]:
        assert isinstance(step, str), "Все steps должны быть строками"
    for note in data["notes"]:
        assert isinstance(note, str), "Все notes должны быть строками"

    # Проверяем ограничения
    steps_count = len(data["steps"])
    notes_count = len(data["notes"])

    assert 5 <= steps_count <= 8, f"steps: нужно 5-8, получено {steps_count}"
    assert notes_count <= 3, f"notes: максимум 3, получено {notes_count}"

    print(f"[OK] JSON valid: {path}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Использование: python validate_json.py <путь к JSON>")
        sys.exit(1)

    try:
        validate(sys.argv[1])
    except Exception as e:
        print(f"[ERROR] {e}")
        sys.exit(1)

