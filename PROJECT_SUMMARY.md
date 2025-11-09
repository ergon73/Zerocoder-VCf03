# ✅ Проект готов к работе!

## Что было создано

### 📚 Документация

1. **README.md** — общее описание проекта
2. **QUICKSTART.md** — быстрый старт (начни с него!)
3. **human-readme.md** — подробное пошаговое руководство для тебя (53 КБ)
4. **genai-readme.md** — инструкция для AI-агента Cursor (21 КБ)
5. **compare.md** — шаблон для сравнения результатов

### 📝 Промпты

В папке `prompts/`:
- **discount_v1.txt** — базовый промпт (роль → контекст → задача → формат)
- **discount_v2.txt** — улучшенный промпт с few-shot примером

Оба промпта уже готовы к копированию в Cursor Chat!

### 🔧 Утилиты

В папке `scripts/`:

1. **validate_json.py** — проверка JSON на соответствие требованиям
   ```bash
   python scripts/validate_json.py runs/run1.json
   ```

2. **build_artifact.py** — сборка README для пользователя
   ```bash
   python scripts/build_artifact.py
   ```

3. **discount_calculator.py** — CLI калькулятор скидок (опционально)
   ```bash
   python scripts/discount_calculator.py --price 1200 --discount 15 --promo 100
   ```

### 📊 Примеры для тестирования

В папке `runs/`:
- **run1_example.json** — пример валидного ответа для v1
- **run2_example.json** — пример валидного ответа для v2

### 🎯 Артефакт

В папке `artifact/`:
- **README.md** — пример собранной инструкции для пользователя

### ⚙️ Автоматизация

- **check_project.sh** — скрипт для проверки всего проекта
- **.gitignore** — настроен для Python-проектов

## Как использовать

### Вариант А: Самостоятельно (для обучения)

1. Открой **QUICKSTART.md** или **human-readme.md**
2. Следуй инструкциям шаг за шагом
3. Запускай промпты в Cursor
4. Сохраняй ответы в `runs/run1.json` и `runs/run2.json`
5. Сравни результаты в `compare.md`
6. Собери артефакт командой `python scripts/build_artifact.py`

### Вариант Б: Через AI-агента Cursor

1. Дай **genai-readme.md** агенту Cursor
2. Он создаст всё автоматически
3. Проверь результаты
4. При необходимости доработай

## Быстрая проверка работоспособности

```bash
# Сделать скрипты исполняемыми
chmod +x check_project.sh scripts/*.py

# Проверить весь проект
./check_project.sh

# Или по отдельности:
python scripts/validate_json.py runs/run1_example.json
python scripts/build_artifact.py --source runs/run2_example.json
python scripts/discount_calculator.py --price 1200 --discount 15 --promo 100
```

## Структура промпта (из урока VPf03)

```
1. РОЛЬ        — кто ты (system message)
2. КОНТЕКСТ    — ситуация, история
3. ЗАДАЧА      — конкретный вопрос
4. ФОРМАТ      — как нужно ответить (JSON)
```

## Критерии готовности к сдаче

- [ ] Два промпта созданы
- [ ] Два валидных JSON-ответа получены
- [ ] `compare.md` заполнен анализом
- [ ] `artifact/README.md` собран
- [ ] Опционально: калькулятор протестирован
- [ ] Проект на GitHub или в zip

## Технические параметры

- **Модель:** gpt-4o-mini (или доступная)
- **Temperature:** 0.2 (фиксированная для обоих запусков)
- **Формат:** валидный JSON без markdown-блоков
- **Схема:** `{ "title": str, "steps": [str], "notes": [str] }`

## Чему учит задание

✅ Промпт-инжиниринг — основа работы с LLM  
✅ Структурированный подход — роль/контекст/задача/формат  
✅ Итерации — улучшение через few-shot и конкретизацию  
✅ Предсказуемость — фиксация формата и параметров  
✅ Артефакты — превращение ответов в полезные материалы

## Размеры файлов

```
human-readme.md    — 18.7 KB (подробное руководство)
genai-readme.md    — 21.3 KB (инструкция для агента)
README.md          —  6.3 KB (описание проекта)
QUICKSTART.md      —  3.5 KB (быстрый старт)
compare.md         —  5.4 KB (шаблон сравнения)
```

## Полезные команды

```bash
# Git
git init
git add .
git commit -m "feat: домашка по промпт-инжинирингу"

# Проверка
python scripts/validate_json.py runs/*.json

# Сборка
python scripts/build_artifact.py

# Калькулятор (интерактивный режим)
python scripts/discount_calculator.py --interactive
```

## Следующие шаги

1. **Начни с QUICKSTART.md** — выбери свой путь
2. **Запусти промпты** в Cursor с temperature=0.2
3. **Сравни результаты** — заполни compare.md
4. **Собери артефакт** — python scripts/build_artifact.py
5. **Залей на GitHub** или собери zip

---

**Всё готово к работе! 🚀**

Если нужна помощь — открывай соответствующий README файл.

**Удачи с домашкой!**

---

*Проект создан: 2024-11-08*  
*Курс: Вайб-кодинг (VPf03 — Промпт-инжиниринг)*
