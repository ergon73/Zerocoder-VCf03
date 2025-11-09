# 👋 Начни здесь!

## Что это?

Готовый проект для домашки по **промпт-инжинирингу** (урок VPf03).

## С чего начать?

### 📖 Шаг 1: Прочитай один из файлов

**Для быстрого старта:**
👉 **[QUICKSTART.md](QUICKSTART.md)** — что делать в 2 словах

**Для подробного изучения:**
👉 **[human-readme.md](human-readme.md)** — пошаговое руководство с объяснениями

**Для AI-агента:**
👉 **[genai-readme.md](genai-readme.md)** — дай это Cursor, и он сделает всё сам

**Общая информация:**
👉 **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** — что уже готово в проекте

### 🔧 Шаг 2: Проверь работоспособность

```bash
# Сделать скрипты исполняемыми
chmod +x check_project.sh scripts/*.py

# Запустить проверку
./check_project.sh
```

### 🎯 Шаг 3: Запусти промпты

Промпты уже готовы в папке `prompts/`:
- `discount_v1.txt` — базовый
- `discount_v2.txt` — улучшенный

Скопируй их в Cursor Chat с temperature=0.2

### ✅ Готово к сдаче когда:

- [ ] Запущены оба промпта
- [ ] Получены валидные JSON
- [ ] Заполнен compare.md
- [ ] Собран артефакт
- [ ] Залито на GitHub

## Структура проекта

```
📁 prompt-homework/
│
├── 📖 START_HERE.md          ← ТЫ ЗДЕСЬ
├── 📖 QUICKSTART.md          ← начни с этого
├── 📖 human-readme.md        ← подробная инструкция
├── 📖 genai-readme.md        ← для AI-агента
├── 📖 PROJECT_SUMMARY.md     ← что готово
├── 📖 README.md              ← описание
│
├── 📁 prompts/               ← готовые промпты
├── 📁 runs/                  ← сохраняй сюда JSON
├── 📁 scripts/               ← утилиты
├── 📁 artifact/              ← финальный результат
│
├── 📊 compare.md             ← заполни сравнение
└── ⚙️ check_project.sh       ← проверка проекта
```

## Быстрые команды

```bash
# Проверить всё
./check_project.sh

# Проверить JSON
python scripts/validate_json.py runs/run1.json

# Собрать артефакт
python scripts/build_artifact.py

# Калькулятор
python scripts/discount_calculator.py --price 1200 --discount 15 --promo 100
```

## Нужна помощь?

1. **Что делать?** → QUICKSTART.md
2. **Как делать?** → human-readme.md
3. **Пусть AI сделает** → genai-readme.md
4. **Что уже готово?** → PROJECT_SUMMARY.md

---

**Удачи! 🚀**
