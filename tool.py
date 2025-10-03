import json
import os
import shutil

def make_undertale_sav():
    """Создает undertale.sav из файлов в корне скрипта"""
    if not all(os.path.exists(f) for f in ['file0', 'file9', 'undertale.ini']):
        print("Ошибка: В папке скрипта должны быть file0, file9 и undertale.ini")
        return
    
    save_data = {
        "default": "",
        "file9": "",
        "config.ini": "",
        "undertale.ini": "",
        "file0": ""
    }
    
    # Читаем файлы из корня скрипта
    with open('file0', 'r', encoding='utf-8') as f:
        save_data['file0'] = f.read()
    with open('file9', 'r', encoding='utf-8') as f:
        save_data['file9'] = f.read()
    with open('undertale.ini', 'r', encoding='utf-8') as f:
        save_data['undertale.ini'] = f.read()
    
    # Сохраняем в точности как в оригинальном формате
    with open('undertale.sav', 'w', encoding='utf-8') as f:
        f.write('{ "default": "", ')
        f.write(f'"file9": "{escape_for_json(save_data["file9"])}", ')
        f.write(f'"config.ini": "", ')
        f.write(f'"undertale.ini": "{escape_for_json(save_data["undertale.ini"])}", ')
        f.write(f'"file0": "{escape_for_json(save_data["file0"])}" ')
        f.write('}')
    
    print("Файл undertale.sav успешно создан в корне скрипта!")

def escape_for_json(text):
    """Экранирует текст для JSON"""
    return text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\r', '\\r')

def decompile_undertale_sav():
    """Декомпилирует undertale.sav в папку с указанным названием"""
    if not os.path.exists('undertale.sav'):
        print("Ошибка: Файл undertale.sav не найден в корне скрипта")
        return
    
    # Спрашиваем название папки
    folder_name = input("Введите название папки для сохранения: ").strip()
    if not folder_name:
        print("Ошибка: Название папки не может быть пустым")
        return
    
    # Создаем папку если её нет
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
    
    try:
        with open('undertale.sav', 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Пытаемся починить JSON если он сломан
        if '}' in content:
            last_brace = content.rfind('}')
            content = content[:last_brace + 1]
        
        # Парсим JSON
        save_data = json.loads(content)
        
        # Восстанавливаем file0 с правильными переводами строк
        file0_content = save_data.get('file0', '')
        if file0_content:
            file0_content = file0_content.replace('\\r\\n', '\r\n')
            with open(os.path.join(folder_name, 'file0'), 'w', encoding='utf-8', newline='') as f:
                f.write(file0_content.replace('\r\n', '\n'))  # Сохраняем с \n
        
        # Восстанавливаем file9 с правильными переводами строк
        file9_content = save_data.get('file9', '')
        if file9_content:
            file9_content = file9_content.replace('\\r\\n', '\r\n')
            with open(os.path.join(folder_name, 'file9'), 'w', encoding='utf-8', newline='') as f:
                f.write(file9_content.replace('\r\n', '\n'))  # Сохраняем с \n
        
        # Восстанавливаем undertale.ini с правильными переводами строк
        ini_content = save_data.get('undertale.ini', '')
        if ini_content:
            ini_content = ini_content.replace('\\r\\n', '\r\n')
            with open(os.path.join(folder_name, 'undertale.ini'), 'w', encoding='utf-8', newline='') as f:
                f.write(ini_content.replace('\r\n', '\n'))  # Сохраняем с \n
        
        print(f"Файлы успешно сохранены в папку '{folder_name}'!")
        
    except Exception as e:
        print(f"Ошибка при обработке файла: {e}")

def main():
    print("=== Undertale Save Converter ===")
    
    while True:
        print("\nВыберите режим:")
        print("1 - Создать undertale.sav (файлы берутся из корня скрипта)")
        print("2 - Декомпилировать undertale.sav в папку")
        print("3 - Выход")
        
        choice = input("Ваш выбор (1-3): ").strip()
        
        if choice == '1':
            make_undertale_sav()
        elif choice == '2':
            decompile_undertale_sav()
        elif choice == '3':
            break
        else:
            print("Неверный выбор! Введите 1, 2 или 3")

if __name__ == "__main__":
    main()
