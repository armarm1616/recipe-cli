import argparse
import logging
from pathlib import Path

from recipecli import (
    create_slicer,
    create_marinator,
    create_heater,
    Recipe,
    Pipeline
)

logging.basicConfig(
    filename="data/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def parse_args():
    parser = argparse.ArgumentParser(
        description="Программа обработки рецептов"
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Путь к входному файлу"
    )

    parser.add_argument(
        "-o", "--output",
        default="data/output.txt",
        help="Путь к выходному файлу"
    )

    parser.add_argument(
        "-m", "--mode",
        choices=["process", "analyze"],
        default="process",
        help="Режим работы программы"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Подробный вывод"
    )

    parser.add_argument(
        "--thickness",
        type=int,
        default=None,
        help="Толщина нарезки в мм"
    )

    parser.add_argument(
        "--sauce",
        type=str,
        default=None,
        help="Название соуса"
    )

    parser.add_argument(
        "--temperature",
        type=int,
        default=None,
        help="Температура нагрева"
    )

    return parser.parse_args()

def read_ingredients(file_path):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Файл не найден: {file_path}")
    if not path.is_file():
        raise IsADirectoryError(f"Это папка, а не файл: {file_path}")
    ingredients = [
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    return ingredients

def create_operations(args):
    operations = []
    if args.thickness is not None:
        operations.append(create_slicer(args.thickness))
    if args.sauce is not None:
        operations.append(create_marinator(args.sauce))
    if args.temperature is not None:
        operations.append(create_heater(args.temperature))
    if not operations:
        print("Предупреждение: параметры обработки не заданы")
    return operations

def process_ingredients(ingredients, operations, verbose=False):
    pipeline = Pipeline(operations)
    result = ingredients
    for operation in pipeline:
        result = operation(result)
        if verbose:
            print(f"После {operation.__name__}: {result}")
    return result

def write_ingredients(file_path, ingredients):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(ingredients), encoding="utf-8")

def analyze_ingredients(ingredients, operations):
    recipe = Recipe(ingredients)
    for operation in operations:
        recipe(operation)
    print("История операций:", recipe.history())
    print("Количество ингредиентов:", len(recipe))

def main() -> int:
    args = parse_args()
    logging.info("Программа запущена")

    try:
        ingredients = read_ingredients(args.input)
    except FileNotFoundError as error:
        print(f"Ошибка: {error}")
        logging.error(f"Файл не найден: {error}")
        return 1
    except IsADirectoryError as error:
        print(f"Ошибка: {error}")
        logging.error(f"Вместо файла указана папка: {error}")
        return 1
    except UnicodeDecodeError as error:
        print("Ошибка: неправильный формат файла")
        logging.error(f"Ошибка формата файла: {error}")
        return 3
    logging.info(f"Файл успешно прочитан: {args.input}")

    if not ingredients:
        print("Предупреждение: входной файл пустой")
        logging.warning("Входной файл пустой")

    operations = create_operations(args)
    logging.info(f"Выбран режим работы: {args.mode}")
    logging.info(f"Количество операций обработки: {len(operations)}")
    logging.info(f"Количество ингредиентов: {len(ingredients)}")

    if args.mode == "process":
        result = process_ingredients(ingredients, operations, args.verbose)
        print(result)
        try:
            write_ingredients(args.output, result)
            print("Результат сохранён!")
            logging.info(f"Результат сохранён в файл: {args.output}")
        except PermissionError as error:
            print(f"Ошибка записи: {error}")
            logging.error(f"Нет прав на запись: {error}")
            return 2

    elif args.mode == "analyze":
        analyze_ingredients(ingredients, operations)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())