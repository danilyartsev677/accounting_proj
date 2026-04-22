import datetime
from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':
    # Вывод текущей даты при запуске
    print(f"📅 Текущая дата: {datetime.date.today().strftime('%d.%m.%Y')}\n")

    calculate_salary()
    get_employees()