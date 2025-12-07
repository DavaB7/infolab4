import configparser

def parser(ini_string):
    lines = ini_string.split('\n')
    processed_lines = []
    found_section = False

    for line in lines:
        stripped = line.strip()

        if not found_section and stripped.startswith('[') and stripped.endswith(
                ']'):  # добавляет первую глобальную секцию в самое начало
            if any('=' in l for l in processed_lines):
                processed_lines.insert(0, '[global]')
            found_section = True

        processed_lines.append(line)

    if not found_section and any('=' in line for line in processed_lines):  # если из секций только глобальная
        processed_lines.insert(0, '[global]')

    processed_ini = '\n'.join(processed_lines)  # обратно в строчки

    config = configparser.ConfigParser()  # создаёт пустой экземпляр парсера
    config.read_string(processed_ini)  # преобразует INI формат в бинарник
    return {section: dict(config[section]) for section in config.sections()}  # преобразуем секции в словари



import json

def normalize_types(data):
    # превращаем типы
    if isinstance(data, dict):
        return {k: normalize_types(v) for k, v in data.items()}

    if isinstance(data, list):
        return [normalize_types(v) for v in data]

    if isinstance(data, str):
        if data == "true":
            return True
        if data == "false":
            return False
        if data == "null":
            return None

            # целые числа
        try:
            return int(data)
        except:
            pass

        # дробные числа
        try:
            return float(data)
        except:
            pass

        return data  # обычная строка

    return data
# для безопасной замены ковычек
def replace_brackets_safe(text):
    out = []
    inside_str = False
    escape = False

    for ch in text:
        if ch == '"' and not escape:
            inside_str = not inside_str

        if not inside_str:
            if ch == "{":
                ch = "("
            elif ch == "}":
                ch = ")"

        out.append(ch)

        if ch == "\\" and not escape:
            escape = True
        else:
            escape = False

    return ''.join(out)

def json_to_ron(json_str):
    # конвертация JSON-строки в RON-строку

    # удаляем кавычки у ключей
    out = []
    inside_str = False
    escape = False
    i = 0

    while i < len(json_str):
        ch = json_str[i]

        if ch == '"' and not escape:
            inside_str = not inside_str

        out.append(ch)

        # превращаем "key": key:
        if not inside_str and ''.join(out[-3:]) == '": ':
            # найдём начало ключа
            j = len(out) - 4
            while j >= 0 and out[j] != '"':
                j -= 1
            key = ''.join(out[j+1:len(out)-3])
            out = out[:j] + list(key + ": ")

        if ch == "\\" and not escape:
            escape = True
        else:
            escape = False

        i += 1

    ron = ''.join(out)

    # замена {} на ()
    ron = replace_brackets_safe(ron)
    return ron

def generating_ron(data):
    # привести типы в нормальный вид
    normalized = normalize_types(data)

    # превращаем в JSON
    json_str = json.dumps(normalized, ensure_ascii=False, indent=4)

    # JSON в RON
    ron_str = json_to_ron(json_str)

    return ron_str



def main():
    s = """
[global]
even_week = false
group_name = P3132
my_isu = 510771
my_variant = 63
my_name = Балкуев Давид
[Wednesday.class_1]
date = Wednesday, 26 Nov 2025 UTC +03:00
title = Программирование
class_format = Очный
type_title = Лекция
campus_address = ул.Ломоносова, д.9, лит. М
from_time = 13:30
to_time = 15:00
auditory_name = Актовый зал
teacher_name = Гаврилов Антон Валерьевич
[Wednesday.class_2]
date = Wednesday, 26 Nov 2025 UTC +03:00
title = English C1 / Английский язык C1
class_format = Очный
type_title = Практика
campus_address = ул.Ломоносова, д.9, лит. Е
from_time = 15:30
to_time = 17:00
auditory_name = ауд.3213
teacher_name = Власова Ассоль Александровна
[Wednesday.class_3]
date = Wednesday, 26 Nov 2025 UTC +03:00
title = English C1 / Английский язык C1
class_format = Очный
type_title = Практика
campus_address = ул.Ломоносова, д.9, лит. Е
from_time = 17:10
to_time = 18:40
auditory_name = ауд.3213
teacher_name = Власова Ассоль Александровна
[Saturday.class_1]
date = Saturday, 29 Nov 2025 UTC +03:00
title = Россия в истории современных международных отношений
class_format = Дистанционный
type_title = Лекция
from_time = 18:50
to_time = 20:20
teacher_name = Богомазов Николай Иванович
[Saturday.class_2]
date = Saturday, 29 Nov 2025 UTC +03:00
title = Россия в истории современных международных отношений
class_format = Дистанционный
type_title = Практика
from_time = 20:30
to_time = 22:00
teacher_name = Кутлубаева Дария Нуровна
"""
    result = parser(s)
    print(generating_ron(result))
main()
