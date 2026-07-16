import datetime

# Функция для определения дня недели по дате
def get_weekday(day, month, year):
    date = datetime.date(year, month, day)
    # Возвращает название дня недели
    return date.strftime("%A")  # например, 'Monday'

# Функция для проверки високосности года
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

# Функция для подсчёта возраста
def calculate_age(birth_day, birth_month, birth_year):
    today = datetime.date.today()
    birth_date = datetime.date(birth_year, birth_month, birth_day)
    age = today.year - birth_year
    if (today.month, today.day) < (birth_month, birth_day):
        age -= 1
    return age

# Функция для отображения даты в стиле "звуковой табло" из звёздочек
def display_birth_date(day, month, year):
    # Карты цифр в виде 5x5 блоков для более крупного отображения
    digit_map = {
        '0': [
            " *** ",
            "*   *",
            "*   *",
            "*   *",
            " *** "
        ],
        '1': [
            "  *  ",
            " **  ",
            "  *  ",
            "  *  ",
            " *** "
        ],
        '2': [
            " *** ",
            "*   *",
            "   * ",
            "  *  ",
            "*****"
        ],
        '3': [
            " *** ",
            "    *",
            "  ** ",
            "    *",
            " *** "
        ],
        '4': [
            "*   *",
            "*   *",
            "*****",
            "    *",
            "    *"
        ],
        '5': [
            "*****",
            "*    ",
            "**** ",
            "    *",
            "**** "
        ],
        '6': [
            " *** ",
            "*    ",
            "**** ",
            "*   *",
            " *** "
        ],
        '7': [
            "*****",
            "    *",
            "   * ",
            "  *  ",
            " *   "
        ],
        '8': [
            " *** ",
            "*   *",
            " *** ",
            "*   *",
            " *** "
        ],
        '9': [
            " *** ",
            "*   *",
            " ****",
            "    *",
            " *** "
        ],
    }

    day_str = f"{day:02d}"
    month_str = f"{month:02d}"
    year_str = f"{year}"

    all_digits = day_str + month_str + year_str

    # Создаем 5 строк для вывода
    lines = [""] * 5

    for digit in all_digits:
        pattern = digit_map[digit]
        for i in range(5):
            lines[i] += pattern[i] + "  "

    for line in lines:
        print(line)

# Основной блок программы
def main():
    # Запрос данных у пользователя
    day = int(input("Введите день рождения: "))
    month = int(input("Введите месяц рождения: "))
    year = int(input("Введите год рождения: "))

    # Проверка корректности даты
    try:
        birth_date = datetime.date(year, month, day)
    except ValueError:
        print("Некорректная дата! Попробуйте снова.")
        return

    # Определяем день недели
    weekday = get_weekday(day, month, year)
    print(f"День недели: {weekday}")

    # Проверяем високосность
    leap = is_leap_year(year)
    print(f"Год {'високосный' if leap else 'не високосный'}.")

    # Подсчёт возраста
    age = calculate_age(day, month, year)
    print(f"Вам сейчас {age} лет.")

    # Выводим дату в стиле "табло"
    print("Дата рождения в стиле табло:")
    display_birth_date(day, month, year)

if __name__ == "__main__":
    main()