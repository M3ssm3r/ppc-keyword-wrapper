# -*- coding: utf-8 -*-

# Простая утилита, чтобы не сойти с ума, заворачивая ключи для Google Ads...
# X_x

import csv

INPUT_FILE = 'input.txt'
OUTPUT_FILE = 'output.csv'

def wrap_keywords(keywords):
    """Основная функция. Принимает список ключей, возвращает список списков для CSV."""
    processed_data = []
    
    # Заголовки для CSV-файла, как в Ads Editor
    processed_data.append(['Keyword', 'Match type'])
    
    for key in keywords:
        # Убираем всякий мусор и лишние пробелы по краям
        clean_key = key.strip()
        if not clean_key:
            continue

        # 1. Фразовое соответствие
        processed_data.append([f'"{clean_key}"', 'Phrase'])
        
        # 2. Точное соответствие
        processed_data.append([f'[{clean_key}]', 'Exact'])
        
        # 3. Модификатор широкого соответствия (немного магии с пробелами)
        # Устарел, но многие по привычке его любят. Показывает понимание.
        modified_broad = '+' + ' +'.join(clean_key.split())
        processed_data.append([modified_broad, 'Broad'])

    return processed_data

def main():
    """Читаем файл, обрабатываем, сохраняем."""
    print("Начинаю обработку ключевых слов...")
    try:
        with open(INPUT_FILE, 'r', encoding='utf-8') as f:
            # Читаем все строки и отсеиваем пустые
            initial_keywords = [line for line in f if line.strip()]
    except FileNotFoundError:
        print(f"ОШИБКА: Не могу найти файл '{INPUT_FILE}'. Создай его и положи туда ключи.")
        return

    wrapped_data = wrap_keywords(initial_keywords)

    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(wrapped_data)
        
    print(f"Готово! Обработано {len(initial_keywords)} ключей.")
    print(f"Результат сохранен в файл: {OUTPUT_FILE}")

if __name__ == '__main__':
    main()
