INI_SECTION_OPEN = "["
INI_SECTION_CLOSE = "]"
INI_COMMENT = [";", '#']
INI_EQUALS = "="
INI_NEWLINE = "\n"
INI_WHITESPACE = ["\t", " "]

# ищем начала секций
def lex_section_name(s):
    if s[0] == INI_SECTION_OPEN:
        s = s[1:]
        for i in range(len(s)):
            if s[i] == INI_SECTION_CLOSE:
                return s[:i].strip(), s[i + 1:].strip()
            elif s[i] == INI_NEWLINE:
                raise Exception("Незакрытая секция")
        raise Exception("Незакрытая секция")
    else:
        return None, s


# заголовки переменных
def lex_key(s):
    if "=" in s:
        for i in range(len(s)):
            if s[i] == INI_EQUALS:
                return s[:i].strip(), s[i + 1:]
            elif s[i] == INI_NEWLINE:
                raise Exception("Нет имени")
    else:
        return None, s

# содержимое или значения перменных
def lex_value(s):
    for i in range(len(s)):
        if s[i] in INI_COMMENT:
            return s[:i].strip(), s[i:]
        elif s[i] == INI_NEWLINE:
            return s[:i].strip(), s[i + 1:]

    return s.strip(), ""

# Проверка на наличие коммов
def lex_comment(s):
    if s != "" and s[0] in INI_COMMENT:
        for i in range(len(s)):
            if s[i] == INI_NEWLINE:
                return s[1:i].strip(), s[i + 1:]
        return s[1:].strip(), ""
    else:
        return None, s

def lex_new_line(s):
    if s != "" and s[0] == INI_NEWLINE:
        return True, s[1:]
    else:
        return None, s

def lex_whitespace(s):
    if s != "" and s[0] in INI_WHITESPACE:
        return True, s[1:]
    else:
        return None, s

def lex_for_ini(s):
    tokens = []
    line_counter = 1
    while len(s) != 0:

        #  комментарии
        comment, s = lex_comment(s)
        if comment != None:
            tokens.append(("COMMENT", comment))
            continue

        #  пробелы
        while True:
            whitespace, s = lex_whitespace(s)
            if whitespace is None:
                break


        # подсчёт количества новых строк для обнаружения ошибок
        newline, s = lex_new_line(s)
        if newline != None:
            line_counter += 1
            continue

        #  секции
        section_name, s = lex_section_name(s)
        if section_name != None:
            tokens.append(("SECTIONS", section_name))
            continue

        #  ключ - значения
        key, s = lex_key(s)
        if key != None:
            value, s = lex_value(s)
            tokens.append(("KEY_VALUE", key, value))
            continue
        raise Exception(f"Ошибка в {line_counter}: '{s[0]}'")

    return tokens


def consolidation(tokens):  # производит десереализацию и преобразует в питоновский словарь
    result = {}
    current_section = "global"
    result[current_section] = {}

    for token in tokens:
        if token[0] == "SECTIONS":
            current_section = token[1]
            if current_section not in result:
                result[current_section] = {}
        elif token[0] == "KEY_VALUE":
            key, value = token[1], token[2]
            result[current_section][key] = value
    return result



RON_OBJECT_OPEN = "("
RON_OBJECT_CLOSE = ")"
RON_ARRAY_OPEN = "["
RON_ARRAY_CLOSE = "]"
RON_COLON = ":"
RON_COMMA = ","
RON_QUOTE = '"'
RON_NONE = "None"
RON_BOOLEAN_TRUE = "true"
RON_BOOLEAN_FALSE = "false"


def generating_ron(result, indent_level=0):
    lines = []
    indent = "\t" * indent_level
    inner_indent = "\t" * (indent_level + 1)
    lines.append(indent + RON_OBJECT_OPEN)
    keys = list(result.keys())
    i = 0
    while i < len(keys):
        key = keys[i]
        value = result[key]

        if isinstance(value, dict):
            line_content = f"{inner_indent}{key}{RON_COLON} {generating_ron(value, indent_level + 1)}"
        else:
            line_content = f"{inner_indent}{key}{RON_COLON} {convert_value_to_ron(value)}"

        if i < len(keys) - 1:
            line_content += RON_COMMA

        lines.append(line_content)
        i += 1

    lines.append(indent + RON_OBJECT_CLOSE)
    return "\n".join(lines)


def convert_value_to_ron(value):
    if isinstance(value, (list, tuple)):
        items = [convert_value_to_ron(item) for item in value]
        return RON_ARRAY_OPEN + ", ".join(items) + RON_ARRAY_CLOSE

    if isinstance(value, dict):  # Обработка вложенных объектов (хоть в ини и нет вложки)
        return generating_ron(value)

    value_str = str(value)

    if value_str == "":  # кавычки
        return RON_QUOTE + RON_QUOTE

    if value_str.lower() in (RON_BOOLEAN_TRUE, RON_BOOLEAN_FALSE):  # типом boolean
        return value_str.lower()

    if value_str.lower() in ("null", RON_NONE.lower()):  # типы none и null
        return RON_NONE

    try:  #дробные и целые числа
        if "." in value_str:
            return float(value_str)
        return int(value_str)
    except ValueError:
        pass

    if ((value_str[0] == RON_QUOTE and value_str[-1] == RON_QUOTE) or
            (value_str[0] == "'" and value_str[-1] == "'")):  # если значение уже в кавычках
        return value_str

    return RON_QUOTE + value_str + RON_QUOTE  # добавляем кавычки, если их нет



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
    tokens = lex_for_ini(s)
    result = consolidation(tokens)
    print(generating_ron(result))
main()