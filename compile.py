import sys
import ast
import os
from pprint import pprint

import astunparse

import lexer
import parser
import py_parser


def translate_code(source_code):
    """Транслирует код из Lua в Python"""
    try:
        # Лексический анализ
        tokens = lexer.lexer(source_code)

        # Синтаксический анализ (парсинг в AST Lua)
        ast_ = parser.parse(tokens)

        # Преобразование AST Lua в AST Python
        py_ast = py_parser.ast_to_py_ast(ast_)

        # Генерация кода Python
        python_code = astunparse.unparse(py_ast)
        return python_code
    except Exception as e:
        return f"Ошибка трансляции: {str(e)}"


def read_from_file(filepath):
    """Чтение кода из файла"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return None
    except Exception as e:
        return None


def main_menu():
    """Главное меню программы"""
    print("=" * 50)
    print("Lua-to-Python транслятор")
    print("=" * 50)

    while True:
        print("\nВыберите действие:")
        print("1. Загрузить код из файла")
        print("2. Ввести код вручную")
        print("3. Выход")

        choice = input("Ваш выбор (1-3): ").strip()

        if choice == "1":
            filepath = input("Введите путь к файлу (.lua): ").strip()
            if not filepath:
                print("Путь не указан!")
                continue

            if not os.path.exists(filepath):
                print(f"Файл не найден: {filepath}")
                continue

            if not filepath.lower().endswith('.lua'):
                print("Рекомендуется использовать файлы с расширением .lua")
                continue_user = input("Продолжить? (y/n): ").lower()
                if continue_user != 'y':
                    continue

            source = read_from_file(filepath)
            if source is None:
                print("Ошибка чтения файла!")
                continue

            print(f"\nЗагружен код из файла: {filepath}")
            print("-" * 50)
            print("Исходный код (Lua):")
            print("-" * 50)
            print(source)
            print("-" * 50)

            translate_and_display(source)

        elif choice == "2":
            print("\nВведите Lua код (для завершения ввода введите пустую строку):")
            print("-" * 50)

            lines = []
            line_number = 1
            while True:
                try:
                    line = input(f"[{line_number:3d}] ")
                    if line == "":
                        break
                    lines.append(line)
                    line_number += 1
                except EOFError:
                    print()
                    break

            source = "\n".join(lines)
            if not source.strip():
                print("Код не введен!")
                continue

            print("-" * 50)
            print("Исходный код (Lua):")
            print("-" * 50)
            print(source)
            print("-" * 50)

            translate_and_display(source)

        elif choice == "3":
            print("\nВыход из программы...")
            break

        else:
            print("Неверный выбор! Попробуйте снова.")


def translate_and_display(source):
    """Транслирует код и отображает результат"""
    print("\nТрансляция...")

    python_code = translate_code(source)

    print("-" * 50)
    print("Результат трансляции (Python):")
    print("-" * 50)
    print(python_code)
    print("-" * 50)

    # Сохранение результата
    save_choice = input("\nСохранить результат в файл? (y/n): ").lower()
    if save_choice == 'y':
        filename = input("Введите имя файла для сохранения (по умолчанию: output.py): ").strip()
        if not filename:
            filename = "output.py"
        elif not filename.endswith('.py'):
            filename += '.py'

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(python_code)
            print(f"Результат сохранен в файл: {filename}")
        except Exception as e:
            print(f"Ошибка сохранения файла: {str(e)}")


def run_with_args():
    """Запуск с аргументами командной строки"""
    if len(sys.argv) > 1:
        # Если передан путь к файлу как аргумент
        filepath = sys.argv[1]
        if not os.path.exists(filepath):
            print(f"Файл не найден: {filepath}")
            return

        source = read_from_file(filepath)
        if source is None:
            print("Ошибка чтения файла!")
            return

        print(f"Трансляция файла: {filepath}")
        python_code = translate_code(source)

        print("\n" + "=" * 50)
        print("Результат трансляции:")
        print("=" * 50)
        print(python_code)

        # Автоматическое сохранение
        output_file = os.path.splitext(filepath)[0] + '.py'
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(python_code)
            print(f"\nРезультат сохранен в: {output_file}")
        except Exception as e:
            print(f"Ошибка сохранения: {str(e)}")
    else:
        # Запуск интерактивного меню
        main_menu()


if __name__ == '__main__':
    run_with_args()
