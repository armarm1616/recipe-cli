# Recipe CLI

## Описание
Программа для обработки ингредиентов рецепта с помощью Python.

## Возможности
- Нарезка ингредиентов.
- Добавление соуса.
- Нагрев ингредиентов.
- Последовательная обработка.
- Анализ рецепта.
- Сохранение результатов в файл.

## Требования
- Python 3.10 или новее.

## Установка
Склонируйте репозиторий и перейдите в папку проекта.

## Запуск
```bash
python main.py -i data/ingredients.txt
```

## Режимы работы

Обработка:
```bash
python main.py -i data/ingredients.txt --mode process --thickness 5
```

Анализ:
```bash
python main.py -i data/ingredients.txt --mode analyze --sauce tomato
```

## Параметры
- `-i`, `--input` — входной файл.
- `-o`, `--output` — выходной файл.
- `-m`, `--mode` — режим работы.
- `-v`, `--verbose` — подробный вывод.
- `--thickness` — толщина нарезки.
- `--sauce` — название соуса.
- `--temperature` — температура нагрева.

## Пример входных данных
```text
Картофель
Морковь
Лук
Помидор
```

## Тестирование

Тесты написаны на pytest. Настройки лежат в `pytest.ini`, путь к пакету указывать вручную не нужно.

```bash
pip install -r requirements.txt
pytest tests/ -v
```

Только один файл:

```bash
pytest tests/test_factories.py -v
```

Всего 50 тестов: фабрики, декораторы, `Recipe`, `Pipeline`, граничные случаи, логирование и коды выхода CLI.

## Покрытие кода

```bash
coverage run -m pytest tests/ -v
coverage report -m
coverage html
```

Папка `tests` исключена из подсчёта (`.coveragerc`). Общее покрытие: **98%**. Не покрыты 3 строки в `main.py`. Подробный отчёт и анализ — в `REPORT_COVERAGE.md`. HTML-отчёт открывается в `htmlcov/index.html`.

## Структура проекта
- `src/recipecli` — основные модули программы.
- `tests` — автоматические тесты.
- `data` — входные и выходные файлы.
- `examples` — примеры.

## Разработка
Проект поддерживает анализ рецептов и последовательную обработку ингредиентов.

## Коды завершения
- `0` — программа выполнена успешно.
- `1` — ошибка чтения входного файла.
- `2` — ошибка записи выходного файла.
- `3` — неправильный формат входного файла.

## Лицензия
MIT.

## Автор
Арман, группа ИТ-3
Учебный проект по Python.

## Логирование

Логирование настраивается в `src/recipecli/logger.py` функцией `setup_logging(log_file, verbose)`.
Сообщения выводятся одновременно в консоль и в файл `data/app.log`
(файл открывается в режиме дозаписи, старые записи не стираются).

Формат записи: `[YYYY-MM-DD HH:MM:SS] [LEVEL] сообщение`

Уровни:
- `DEBUG` — подробности работы (шаги конвейера, вызовы декораторов);
- `INFO` — ход программы (файл прочитан, режим, результат сохранён);
- `WARNING` — предупреждения (параметры обработки не заданы, файл пуст);
- `ERROR` — ошибки (файл не найден, нет прав на запись).

Без флага `-v` в консоли видны `INFO`, `WARNING`, `ERROR`. С флагом `-v` видны и `DEBUG`.
В файл `data/app.log` всегда пишутся все уровни.

```bash
python main.py -i data/ingredients.txt --thickness 5
python main.py -i data/ingredients.txt --thickness 5 -v
```

## Отладка

Для отладки используется PyCharm:
1. Кликните слева от номера строки, появится красная точка останова.
2. Запустите файл через правую кнопку мыши → `Debug`.
3. Управление: `F8` — Step Over, `F7` — Step Into, значения переменных видны в окне `Debug`,
   выражения можно вычислять в поле `Evaluate expression`.

Вариант без IDE: `python -m pdb main.py -i data/ingredients.txt`.

Багнутый скрипт варианта Closure_3 лежит в `debug/buggy_recipe.py` (исправленная версия),
отчёт о найденных багах — в `REPORT_DEBUGGING.md`.

## Профилирование

Перед запуском задайте путь к пакету: `$env:PYTHONPATH="src"` (PowerShell).

cProfile:
```bash
python -m cProfile -s cumulative main.py -i data/ingredients.txt --mode process --thickness 5 --temperature 100
```

timeit:
```bash
python profiling/timeit_bench.py
```

Результаты лежат в папке `profiling/`, отчёт — в `REPORT_PROFILING.md`.
Файлы профилирования `.prof` и `.out` исключены через `.gitignore`.