import json
import ast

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

        # превращаем "key": в key:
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
    with open("A:\\Workspace\\1\\Codes\\lab4\\output2.txt", encoding="utf-8") as file:
        s = file.read()
    data = ast.literal_eval(s)
    ron_text = generating_ron(data)
    with open("A:\\Workspace\\1\\Codes\\lab4\\output2.ron", "w", encoding="utf-8") as f:
        f.write(ron_text)
main()
