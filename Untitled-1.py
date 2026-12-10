
#1. Базовый класс Персона
class Persona:
    def __init__(self, name: str, surname: str):
        self._name = name
        self._surname = surname

    def get_full_name(self) -> str:
        return f"{self._surname} {self._name}"


# 2. Класс Машина
class Car:
    def __init__(self, manufacturer: str, model: str, price_per_hour: float):
        self.manufacturer = manufacturer
        self.model = model
        self.price_per_hour = price_per_hour
        self.is_available = True

    def get_car_info(self) -> str:
        return f"{self.manufacturer} {self.model}"


# 3. Класс Клиент
class Client(Persona):
    def __init__(self, name: str, surname: str, passport_series: str,
                 id_number: str, mobile_phone: str):
        super().__init__(name, surname)
        self.passport_series = passport_series
        self.id_number = id_number
        self.mobile_phone = mobile_phone

    def pay(self, amount: float) -> None:
        print(f"Клиент {self.get_full_name()} оплатил сумму: {amount:.2f} руб.")


#4. Класс Ремонт 
class Repair:
    def __init__(self, damage_description: str, repair_cost: float):
        self.damage_description = damage_description
        self.repair_cost = repair_cost
        self.is_paid = False

    def pay_for_repair(self) -> None:
        self.is_paid = True
        print(f"Счет за ремонт на сумму {self.repair_cost:.2f} руб. успешно оплачен.")


#5. Класс Аренда 
class Rent:
    HOURS_PER_DAY = 8  

    NEW = "Ожидает рассмотрения"
    PAID = "Оплачен"
    REJECTED = "Отклонен"
    RETURNED = "Автомобиль возвращен"

    def __init__(self, client: Client, car: Car, rent_days: int):
        self.client = client
        self.car = car
        self.rent_days = rent_days
        self.total_cost = 0.0
        self.status = Rent.NEW
        self.reject_reason = ""
        self.repair = None
        self.calculate_cost()

    def calculate_cost(self) -> None:
        self.total_cost = self.car.price_per_hour * Rent.HOURS_PER_DAY * self.rent_days

    def print_rent_info(self) -> None:
        print(f"Договор аренды: клиент {self.client.get_full_name()} "
              f"взял {self.car.get_car_info()} на {self.rent_days} дн.")
        print(f"Общая стоимость аренды: {self.total_cost:.2f} руб.")
        print(f"Статус: {self.status}")
        if self.status == Rent.REJECTED:
            print(f"Причина отказа: {self.reject_reason}")
        if self.repair is not None:
            paid = "оплачен" if self.repair.is_paid else "не оплачен"
            print(f"Ремонт: {self.repair.damage_description}, "
                  f"{self.repair.repair_cost:.2f} руб. ({paid})")


# 6. Класс Администратор 
class Administrator(Persona):
    def register_return(self, rent: Rent) -> None:
        rent.status = Rent.RETURNED
        rent.car.is_available = True
        print(f"Администратор {self.get_full_name()} зарегистрировал возврат "
              f"автомобиля ({rent.car.get_car_info()}).")

    def register_damage(self, rent: Rent, repair: Repair) -> None:
        rent.repair = repair
        print(f"Администратор {self.get_full_name()} зарегистрировал повреждение: "
              f"{repair.damage_description}")
        print(f"Выставлен счет за ремонт: {repair.repair_cost:.2f} руб.")

    def reject_rent(self, rent: Rent, reason: str) -> None:
        rent.status = Rent.REJECTED
        rent.reject_reason = reason
        rent.car.is_available = True
        print(f"Администратор {self.get_full_name()} отклонил заявку. Причина: {reason}")


#Вспомогательные функции ввода с проверкой 
def input_text(prompt: str) -> str:
    """Читает непустую строку."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ошибка ввода!\nПовторите ввод")


def input_int(prompt: str, min_value: int, max_value: int) -> int:
    """Читает целое число в диапазоне [min_value, max_value]."""
    while True:
        try:
            value = int(input(prompt).strip())
            if min_value <= value <= max_value:
                return value
        except ValueError:
            pass
        print("Ошибка ввода!\nПовторите ввод")


def input_float(prompt: str) -> float:
    """Читает положительное вещественное число."""
    while True:
        try:
            value = float(input(prompt).strip().replace(",", "."))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Ошибка ввода!\nПовторите ввод")


def input_digits(prompt: str, length: int) -> str:
    """Читает строку из ровно length цифр."""
    while True:
        value = input(prompt).strip()
        if value.isdigit() and len(value) == length:
            return value
        print(f"Ошибка ввода! Нужно ввести {length} цифр.\nПовторите ввод")


def pause() -> None:
    input("\nНажмите \"Ввод\" для продолжения")


# ---------- Функции меню ----------
def show_cars(cars: list) -> None:
    print("Список автомобилей:")
    for i, car in enumerate(cars, 1):
        state = "доступен" if car.is_available else "занят"
        print(f"{i}. {car.get_car_info()} - {car.price_per_hour:.2f} руб./час ({state})")


def show_rents(rents: list) -> None:
    if not rents:
        print("Заказов пока нет.")
        return
    for i, rent in enumerate(rents, 1):
        print(f"--- Заказ №{i} ---")
        rent.print_rent_info()


def create_rent(cars: list, rents: list) -> None:
    available = [c for c in cars if c.is_available]
    if not available:
        print("Нет доступных автомобилей.")
        return

    print("Доступные автомобили:")
    for i, car in enumerate(available, 1):
        print(f"{i}. {car.get_car_info()} - {car.price_per_hour:.2f} руб./час")
    car = available[input_int("Выберите автомобиль: ", 1, len(available)) - 1]

    print("\nЗаполните форму заказа:")
    surname = input_text("Фамилия: ")
    name = input_text("Имя: ")
    passport = input_digits("Серия и номер паспорта (10 цифр): ", 10)
    id_number = input_text("Идентификационный номер: ")
    phone = input_text("Мобильный телефон: ")
    days = input_int("Срок аренды (дней, от 1 до 365): ", 1, 365)

    client = Client(name, surname, passport, id_number, phone)
    rent = Rent(client, car, days)
    car.is_available = False  # резервируем автомобиль до решения администратора
    rents.append(rent)

    print("\nЗаказ оформлен.")
    rent.print_rent_info()


def choose_rent(rents: list, condition, message: str):
    """Предлагает выбрать заказ, подходящий под условие condition."""
    suitable = [r for r in rents if condition(r)]
    if not suitable:
        print(message)
        return None
    for i, rent in enumerate(suitable, 1):
        print(f"{i}. {rent.client.get_full_name()} - {rent.car.get_car_info()}, "
              f"{rent.total_cost:.2f} руб. [{rent.status}]")
    return suitable[input_int("Выберите заказ: ", 1, len(suitable)) - 1]


def pay_rent(rents: list) -> None:
    rent = choose_rent(rents, lambda r: r.status == Rent.NEW,
                       "Нет заказов, ожидающих оплаты.")
    if rent is None:
        return
    rent.client.pay(rent.total_cost)
    rent.status = Rent.PAID


def reject_rent(admin: Administrator, rents: list) -> None:
    rent = choose_rent(rents, lambda r: r.status == Rent.NEW,
                       "Нет заявок для отклонения.")
    if rent is None:
        return
    reason = input_text("Укажите причину отказа: ")
    admin.reject_rent(rent, reason)


def register_return(admin: Administrator, rents: list) -> None:
    rent = choose_rent(rents, lambda r: r.status == Rent.PAID,
                       "Нет автомобилей, ожидающих возврата.")
    if rent is None:
        return
    admin.register_return(rent)

    print("Автомобиль поврежден?\n1 - Да\n2 - Нет")
    if input_int("> ", 1, 2) == 1:
        description = input_text("Описание повреждения: ")
        cost = input_float("Стоимость ремонта (руб.): ")
        admin.register_damage(rent, Repair(description, cost))


def pay_repair(rents: list) -> None:
    rent = choose_rent(rents,
                       lambda r: r.repair is not None and not r.repair.is_paid,
                       "Нет неоплаченных счетов за ремонт.")
    if rent is None:
        return
    rent.client.pay(rent.repair.repair_cost)
    rent.repair.pay_for_repair()


# ---------- Главная программа ----------
def main() -> None:
    cars = [
        Car("Toyota", "Camry", 50.0),
        Car("Kia", "Rio", 30.0),
        Car("Hyundai", "Solaris", 32.0),
        Car("BMW", "X5", 120.0),
    ]
    admin = Administrator("Иван", "Петров")
    rents = []

    select_item = 0
    while select_item != 9:
        print("\n" * 2 + "=" * 40)
        print("Приложение «Прокат автомобилей»")
        print("=" * 40)
        print("Выберите действие:")
        print("1 - Показать список автомобилей")
        print("2 - Оформить аренду (клиент)")
        print("3 - Оплатить заказ (клиент)")
        print("4 - Показать все заказы")
        print("5 - Отклонить заявку (администратор)")
        print("6 - Зарегистрировать возврат автомобиля (администратор)")
        print("7 - Оплатить счет за ремонт (клиент)")
        print("9 - Выход")

        try:
            select_item = int(input("> ").strip())
        except ValueError:
            select_item = 0
            print("Ошибка ввода!\nПовторите ввод")
            pause()
            continue

        print()
        if select_item == 1:
            show_cars(cars)
        elif select_item == 2:
            create_rent(cars, rents)
        elif select_item == 3:
            pay_rent(rents)
        elif select_item == 4:
            show_rents(rents)
        elif select_item == 5:
            reject_rent(admin, rents)
        elif select_item == 6:
            register_return(admin, rents)
        elif select_item == 7:
            pay_repair(rents)
        elif select_item == 9:
            print("Работа программы завершена.")
            break
        else:
            print("Нет такого пункта меню!")
        pause()


if __name__ == "__main__":
    main()