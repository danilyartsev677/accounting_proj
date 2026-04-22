import datetime
from application.salary import *
from application.db.people import *

if __name__ == '__main__':
    print(f"📅 Текущая дата (dirty_main): {datetime.date.today().strftime('%d.%m.%Y')}\n")

    calculate_salary()
    get_employees()