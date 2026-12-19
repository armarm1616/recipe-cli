# Отчёт о покрытии кода

## Команды

```bash
python -m coverage run -m pytest tests/ -v
python -m coverage report -m
```

Из подсчёта исключена папка `tests` (настройка в `.coveragerc`), поэтому в процентах учтён только код программы.

## Результат

Тестов: 50, все проходят. Общее покрытие: **98%**.

```text
Name                                               Stmts   Miss  Cover   Missing
main.py                                               89      3    97%   90, 101, 157
src\recipecli\__init__.py                              6      0   100%
src\recipecli\analyzers\__init__.py                    2      0   100%
src\recipecli\analyzers\recipe_analyzer.py            14      0   100%
src\recipecli\decorators\__init__.py                   2      0   100%
src\recipecli\decorators\recipe_decorators.py         31      0   100%
src\recipecli\factories\__init__.py                    2      0   100%
src\recipecli\factories\ingredient_operations.py      19      0   100%
src\recipecli\logger.py                               18      0   100%
src\recipecli\pipeline\__init__.py                     2      0   100%
src\recipecli\pipeline\processor.py                   15      0   100%
TOTAL                                                200      3    98%
```

## Анализ

Хуже всего покрыт `main.py` (97%), остальные модули покрыты полностью. Не выполнены 3 строки:

- **Строка 90**: добавление нагрева (`create_heater`) при указании `--temperature`. Тесты CLI запускали программу только с `--thickness` и `--sauce`.
- **Строка 101**: отладочное сообщение `logger.debug(...)` в режиме `--verbose`. Тесты не вызывали `process_ingredients` с `verbose=True`.
- **Строка 157**: `raise SystemExit(main())` в блоке `if __name__ == "__main__"`. Тесты импортируют `main()` и вызывают её напрямую, поэтому точка входа скрипта не запускается. Для таких строк обычно не пишут отдельных тестов.

Строки 90 и 101 можно покрыть двумя короткими тестами (запуск с `--temperature` и с `--verbose`).