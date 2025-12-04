# Лабораторная работа №7  
## Логирование и обработка ошибок в Python

*Студент:* Сагор Афсар Уддин  
*Группа:* P3123 

## 🎯 Цели работы

- освоить разработку параметризуемых декораторов;  
- научиться разделять ответственность функций (бизнес-логика) и декоратора (сквозная логика — логирование);  
- научиться обрабатывать исключения, возникающие при работе с внешними API;  
- освоить логирование в разные типы потоков (sys.stdout, io.StringIO, logging.Logger, файл);  
- научиться тестировать функции и поведение логирования с помощью unittest.  

## 📌 Структура проекта
---

# 1️⃣ Декоратор logger

Декоратор поддерживает три режима логирования:

1. **Обычный поток вывода (sys.stdout)** — используется метод handle.write().  
2. **Любой поток, реализующий интерфейс файла (io.StringIO).  
3. **Объект logging.Logger** — используется info() и error().

### ✨ Основные возможности декоратора:

- логирование старта вызова функции и её аргументов (INFO);
- логирование успешного результата (INFO);
- при ошибке — запись типа и текста исключения (ERROR) и повторный проброс исключения;
- использование functools.wraps, чтобы не менять сигнатуру функции.

### 📄 Исходный код декоратора (фрагмент):

```python
@wraps(func)
def wrapper(*args, **kwargs):
    log_info(handle, f"Calling {func.name_} with args={args}, kwargs={kwargs}")
    try:
        result = func(*args, **kwargs)
    except Exception as exc:
        log_error(handle, f"{func.name} raised {type(exc).name_}: {exc}")
        raise
    log_info(handle, f"{func.name_} returned {result!r}")
    return result
```
Полный код находится в файле logger_decorator.py.


## Функция get_currencies

Функция реализует только бизнес-логику:
— делает запрос к API ЦБ РФ,
— извлекает поле "Valute",
— возвращает словарь курсов валют.

 ## Важное требование:

функция не логирует ничего, а только выбрасывает исключения.
Логирование делает декоратор.

## Возможные исключения:

# Ситуация	Исключение

API недоступен	ConnectionError
Некорректный JSON	ValueError
Нет ключа "Valute"	KeyError
Валюта отсутствует	KeyError
Неверный тип данных	TypeError

## Пример исходного кода (фрагмент):
```python
if response.status_code != 200:
    raise ConnectionError("API returned unexpected status")

try:
    data = response.json()
except ValueError:
    raise ValueError("Invalid JSON")

if "Valute" not in data:
    raise KeyError("Key 'Valute' not found")

if code not in valute:
    raise KeyError(f"Currency '{code}' not found")
```
Полный код находится в currencies.py.


---

## Файл-логирование

# По заданию реализован логгер:

file_logger = logging.getLogger("currency_file")
handler = logging.FileHandler("currency.log", encoding="utf-8")

И отдельная логируемая версия функции:

logged_get_currencies = logger(handle=file_logger)(get_currencies)

Логи сохраняются в файл currency.log.

## Демонстрационный пример — solve_quadratic

# Функция решает квадратное уравнение и показывает уровни логирования:

INFO — два корня;

WARNING — дискриминант < 0;

ERROR — неверные типы данных;

CRITICAL — невозможная ситуация a = 0 и b = 0.

## Пример вызовов:

solve_quadratic(1, -3, 2)    # INFO
solve_quadratic(1, 0, 1)     # WARNING
solve_quadratic("abc", 2, 3) # ERROR
solve_quadratic(0, 0, 5)     # CRITICAL


## Пример логов из stdout:

INFO: Calling get_currencies with args=(['USD'],)
INFO: get_currencies returned {'USD': 93.2}

## Пример логов из StringIO (при ошибке):

ERROR: divide raised ZeroDivisionError: division by zero

# Пример логов из файла currency.log:

2025-01-14 12:15:02 | currency_file | INFO | Calling get_currencies with args=(['USD'],)
2025-01-14 12:15:03 | currency_file | INFO | get_currencies returned {'USD': 93.40}


## Тестирование

Тесты находятся в папке tests/ и включают:

# test_currencies.py

корректный возврат курса;

отсутствие валюты → KeyError;

недоступный URL → ConnectionError;

некорректный JSON → ValueError.


# test_logger.py

проверка INFO-логов;

проверка ERROR при исключениях;

проверка проброса исключений;

тестирование через io.StringIO.


# test_quadratic.py

два корня;

один корень;

дискриминант < 0;

неверные типы → ValueError;

ситуация a = 0 и b = 0 → ValueError + CRITICAL.


# Запуск всех тестов:

python -m unittest discover -s tests

## Выводы

Лабораторная работа выполнена полностью.
Реализован параметризуемый декоратор logger, корректная функция get_currencies, пример solve_quadratic и полноценные модульные тесты.
Все тесты успешно проходят, логирование работает во всех режимах.


🔗 Ссылка на репозиторий GitHub
https://github.com/sagorgit/lab7_currency_logger/edit/main/
