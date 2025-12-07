import time
import importlib.util
import sys
from io import StringIO

# Полные пути к файлам
NO_LIB = "A:\\Workspace\\1\\Codes\\lab4\\nolib.py"
W_LIB = "A:\\Workspace\\1\\Codes\\lab4\\wlib.py"

def benchmark(file_path):
    # Перенаправляем stdout в буфер, чтобы не засорять консоль
    original_stdout = sys.stdout
    sys.stdout = StringIO()

    start_time = time.time()
    for _ in range(100):
        spec = importlib.util.spec_from_file_location("module_test", file_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.main()  #  вызываем main
    total_time = time.time() - start_time

    # Восстанавливаем stdout
    sys.stdout = original_stdout

    print(f"{file_path.split('\\')[-1]}")
    print(f"{total_time:.15f} seconds")
    return total_time

# Запуск
time1 = benchmark(NO_LIB)
time2 = benchmark(W_LIB)
