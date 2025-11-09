import json
import pathlib


def build_artifact():
    """Создаёт README.md для пользователя из финального JSON"""

    # Читаем финальный ответ (v2)
    source_path = pathlib.Path("runs/run2.json")
    target_path = pathlib.Path("artifact/README.md")

    data = json.loads(source_path.read_text(encoding="utf-8"))

    # Извлекаем данные
    title = data["title"]
    steps = data["steps"]
    notes = data["notes"]

    # Собираем markdown
    lines = [
        f"# {title}",
        "",
        "## Что делать",
        ""
    ]

    # Добавляем шаги
    for i, step in enumerate(steps, 1):
        lines.append(f"{i}. {step}")

    lines.extend(["", "## Заметки", ""])

    # Добавляем заметки
    for note in notes:
        lines.append(f"- {note}")

    # Сохраняем
    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"[OK] Artifact created: {target_path}")


if __name__ == "__main__":
    build_artifact()

