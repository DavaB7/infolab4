import ast

# Константы для XML
XML_PROLOG = '<?xml version="1.0" encoding="UTF-8"?>'
XML_START_TAG_OPEN = '<'
XML_START_TAG_CLOSE = '>'
XML_END_TAG_OPEN = '</'
XML_END_TAG_CLOSE = '>'

def escape_xml(text):
    #Экранирование специальных символов для XML
    return str(text)\
        .replace("&", "&amp;")\
        .replace("<", "&lt;")\
        .replace(">", "&gt;")\
        .replace('"', "&quot;")\
        .replace("'", "&apos;")

def generating_xml(result, current_tag="schedule", indent_level=0):
    # Рекурсивная генерация XML из словаря/списка Python
    lines = []
    indent = "\t" * indent_level
    inner_indent = "\t" * (indent_level + 1)

    # Пролог и корневой тег
    if indent_level == 0:
        lines.append(XML_PROLOG)
        lines.append(f"{XML_START_TAG_OPEN}{current_tag}{XML_START_TAG_CLOSE}")

    for key, value in result.items():
        if isinstance(value, dict):
            # влож словарь в новый тег
            lines.append(f"{inner_indent}{XML_START_TAG_OPEN}{key}{XML_START_TAG_CLOSE}")
            lines.append(generating_xml(value, key, indent_level + 1))
            lines.append(f"{inner_indent}{XML_END_TAG_OPEN}{key}{XML_END_TAG_CLOSE}")
        elif isinstance(value, (list, tuple)):
            # Список в несколько одинаковых тегов
            for item in value:
                if isinstance(item, dict):
                    lines.append(f"{inner_indent}{XML_START_TAG_OPEN}{key}{XML_START_TAG_CLOSE}")
                    lines.append(generating_xml(item, key, indent_level + 1))
                    lines.append(f"{inner_indent}{XML_END_TAG_OPEN}{key}{XML_END_TAG_CLOSE}")
                else:
                    lines.append(f"{inner_indent}{XML_START_TAG_OPEN}{key}{XML_START_TAG_CLOSE}"
                                 f"{escape_xml(item)}"
                                 f"{XML_END_TAG_OPEN}{key}{XML_END_TAG_CLOSE}")
        else:
            # Простое значение
            lines.append(f"{inner_indent}{XML_START_TAG_OPEN}{key}{XML_START_TAG_CLOSE}"
                         f"{escape_xml(value)}"
                         f"{XML_END_TAG_OPEN}{key}{XML_END_TAG_CLOSE}")

    # Закрытие корневого тега
    if indent_level == 0:
        lines.append(f"{XML_END_TAG_OPEN}{current_tag}{XML_END_TAG_CLOSE}")

    return "\n".join(lines)

def main():
    # чтение словаря из файла
    with open("A:\\Workspace\\1\\Codes\\lab4\\output.txt", encoding="utf-8") as file:
        s = file.read()
    data = ast.literal_eval(s)

    xml_output = generating_xml(data)

    with open("A:\\Workspace\\1\\Codes\\lab4\\output.xml", "w", encoding="utf-8") as f:
        f.write(xml_output)

main()
