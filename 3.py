from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date, datetime
from enum import Enum
import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Optional
import uuid


class RacingEngine:
    def __init__(self, model: str, horse_power: int, max_rpm: float):
        self.model = model
        self.horse_power = horse_power
        self.max_rpm = max_rpm
        self.current_rpm = 0.0

    def set_throttle(self, throttle_percent: float):
        clamped = max(0.0, min(1.0, throttle_percent))
        self.current_rpm = self.max_rpm * clamped


class RacingGearbox:
    def __init__(self, max_gears: int):
        self.max_gears = max_gears
        self.current_gear = 1

    def shift_up(self):
        if self.current_gear < self.max_gears:
            self.current_gear += 1

    def shift_down(self):
        if self.current_gear > 1:
            self.current_gear -= 1


class RacingCar:
    def __init__(self, name: str, weight_kg: float, engine: RacingEngine, gearbox: RacingGearbox):
        self.name = name
        self.weight_kg = weight_kg
        self._engine = engine
        self._gearbox = gearbox
        self.current_speed_kmh = 0.0
        self.tire_wear_percent = 0.0

    @property
    def current_gear(self) -> int:
        return self._gearbox.current_gear

    @property
    def current_rpm(self) -> float:
        return self._engine.current_rpm

    def shift_up(self):
        self._gearbox.shift_up()

    def shift_down(self):
        self._gearbox.shift_down()

    def accelerate(self, throttle: float, delta_time_seconds: float):
        self._engine.set_throttle(throttle)
        acceleration = (self._engine.horse_power / self.weight_kg) * self._gearbox.current_gear * 10
        self.current_speed_kmh += acceleration * delta_time_seconds
        self.tire_wear_percent = min(100.0, self.tire_wear_percent + delta_time_seconds * 0.05)

    def brake(self, brake_force: float, delta_time_seconds: float):
        self.current_speed_kmh = max(0.0, self.current_speed_kmh - brake_force * delta_time_seconds)


@dataclass(frozen=True)
class GeoCoordinate:
    latitude: float
    longitude: float


class Dimensions:
    def __init__(self, height_meters: float, weight_tons: float):
        self.height_meters = height_meters
        self.weight_tons = weight_tons


class NavigationCar:
    def __init__(self, license_plate: str, dimensions: Dimensions, start_location: GeoCoordinate):
        self.license_plate = license_plate
        self.dimensions = dimensions
        self.current_location = start_location
        self.current_speed_kmh = 0.0

    def update_telemetry(self, new_location: GeoCoordinate, speed_kmh: float):
        self.current_location = new_location
        self.current_speed_kmh = speed_kmh

    def can_pass_under_bridge(self, bridge_height_meters: float) -> bool:
        return self.dimensions.height_meters < bridge_height_meters


class ServicePart:
    def __init__(self, article_number: str, name: str, price: float):
        self.article_number = article_number
        self.name = name
        self.price = price


class AutoServiceCar:
    def __init__(self, vin: str, brand_and_model: str, mileage_km: int, owner_phone: str):
        self.vin = vin
        self.brand_and_model = brand_and_model
        self.mileage_km = mileage_km
        self.owner_phone = owner_phone
        self._replaced_parts: List[ServicePart] = []

    @property
    def replaced_parts(self) -> tuple:
        return tuple(self._replaced_parts)

    def update_mileage(self, new_mileage: int):
        if new_mileage >= self.mileage_km:
            self.mileage_km = new_mileage

    def install_part(self, part: ServicePart):
        self._replaced_parts.append(part)

    def calculate_parts_total_cost(self) -> float:
        return sum(p.price for p in self._replaced_parts)


class PersonStatus(Enum):
    WITNESS = "Свидетель"
    SUSPECT = "Подозреваемый"
    VICTIM = "Потерпевший"
    WANTED = "В розыске"


@dataclass
class PhysicalTraits:
    height_cm: int
    eye_color: str = ""
    hair_color: str = ""
    distinguishing_marks: str = ""


class PolicePerson:
    def __init__(self, full_name: str, birth_date: date, passport_id: str, traits: PhysicalTraits, status: PersonStatus):
        self.full_name = full_name
        self.birth_date = birth_date
        self.passport_id = passport_id
        self.traits = traits
        self.status = status
        self._case_records: List[str] = []

    @property
    def case_records(self) -> tuple:
        return tuple(self._case_records)

    def change_status(self, new_status: PersonStatus):
        self.status = new_status

    def add_case_record(self, record_description: str):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        self._case_records.append(f"[{timestamp}] {record_description}")


class Position:
    def __init__(self, title: str, base_salary: float):
        self.title = title
        self.base_salary = base_salary


class Employee:
    def __init__(self, full_name: str, tax_id: str, position: Position, hire_date: date):
        self.employee_id = uuid.uuid4()
        self.full_name = full_name
        self.tax_id = tax_id
        self.position = position
        self.hire_date = hire_date
        self.remaining_vacation_days = 28

    def promote(self, new_position: Position):
        self.position = new_position

    def take_vacation(self, days: int) -> bool:
        if days <= 0 or days > self.remaining_vacation_days:
            return False
        self.remaining_vacation_days -= days
        return True


@dataclass(frozen=True)
class DeliveryAddress:
    city: str
    street: str
    building: str
    postal_code: str


class CartItem:
    def __init__(self, product_id: str, product_name: str, unit_price: float, quantity: int):
        self.product_id = product_id
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity


class Customer:
    def __init__(self, email: str):
        self.user_id = uuid.uuid4()
        self.email = email
        self.default_address: Optional[DeliveryAddress] = None
        self.bonus_points = 0.0
        self._cart: List[CartItem] = []

    @property
    def cart(self) -> tuple:
        return tuple(self._cart)

    def add_to_cart(self, item: CartItem):
        for existing in self._cart:
            if existing.product_id == item.product_id:
                existing.quantity += item.quantity
                return
        self._cart.append(item)

    def add_bonus_points(self, points: float):
        self.bonus_points += points


class Tariff:
    def __init__(self, name: str, base_fare: float, price_per_km: float):
        self.name = name
        self.base_fare = base_fare
        self.price_per_km = price_per_km


class TaxiOrder:
    def __init__(self, pickup_address: str, destination_address: str, distance_km: float, tariff: Tariff):
        self.order_id = uuid.uuid4()
        self.pickup_address = pickup_address
        self.destination_address = destination_address
        self.distance_km = distance_km
        self.selected_tariff = tariff
        self.is_completed = False

    def calculate_cost(self) -> float:
        return self.selected_tariff.base_fare + self.distance_km * self.selected_tariff.price_per_km

    def complete_ride(self):
        self.is_completed = True


class Supplier:
    def __init__(self, company_name: str, inn: str):
        self.company_name = company_name
        self.inn = inn


class SupplyBatchItem:
    def __init__(self, sku: str, expected_quantity: int, unit_weight_kg: float):
        self.sku = sku
        self.expected_quantity = expected_quantity
        self.accepted_quantity = 0
        self.unit_weight_kg = unit_weight_kg

    def accept_quantity(self, actual_quantity: int):
        self.accepted_quantity = actual_quantity


class SupplyOrder:
    def __init__(self, waybill_number: str, supplier: Supplier, expected_delivery_date: datetime):
        self.waybill_number = waybill_number
        self.supplier = supplier
        self.expected_delivery_date = expected_delivery_date
        self.is_received = False
        self._items: List[SupplyBatchItem] = []

    @property
    def items(self) -> tuple:
        return tuple(self._items)

    def add_batch_item(self, item: SupplyBatchItem):
        self._items.append(item)

    def calculate_total_weight_kg(self) -> float:
        return sum(i.expected_quantity * i.unit_weight_kg for i in self._items)

    def confirm_warehouse_receipt(self):
        self.is_received = True


class IPaymentMethod(ABC):
    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        pass


class CardPayment(IPaymentMethod):
    def __init__(self, masked_card_number: str):
        self.masked_card_number = masked_card_number

    def process_payment(self, amount: float) -> bool:
        return amount > 0


@dataclass(frozen=True)
class OrderItem:
    product_name: str
    price: float
    count: int


class StoreOrder:
    def __init__(self, customer_email: str, delivery_address: str, items: List[OrderItem]):
        self.order_id = uuid.uuid4()
        self.customer_email = customer_email
        self.delivery_address = delivery_address
        self.is_paid = False
        self._items = list(items)

    @property
    def items(self) -> tuple:
        return tuple(self._items)

    def get_total_amount(self) -> float:
        return sum(i.price * i.count for i in self._items)

    def pay(self, payment_method: IPaymentMethod) -> bool:
        if self.is_paid:
            return False
        self.is_paid = payment_method.process_payment(self.get_total_amount())
        return self.is_paid


class Lab3App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Лабораторная работа №3 — ООП и SOLID")
        self.geometry("820x580")

        self.racing_car = RacingCar("GT-R", 1450, RacingEngine("V8 Twin-Turbo", 650, 8500), RacingGearbox(7))
        self.nav_car = NavigationCar("A123BC77", Dimensions(2.1, 1.8), GeoCoordinate(55.7558, 37.6173))
        self.service_car = AutoServiceCar("1HGBH41JXMN109186", "Toyota Camry", 120000, "+79991234567")

        self.police_person = PolicePerson(
            "Иванов Иван Иванович",
            date(1990, 5, 14),
            "4510 123456",
            PhysicalTraits(182, "Карие", "Чёрные", "Шрам на щеке"),
            PersonStatus.SUSPECT
        )
        self.employee = Employee("Петрова Анна Сергеевна", "770123456789", Position("Junior Developer", 90000), date(2024, 2, 1))
        self.customer = Customer("user@example.com")
        self.customer.default_address = DeliveryAddress("Москва", "Тверская", "10", "125009")

        self.taxi_order: Optional[TaxiOrder] = None
        self.supply_order = SupplyOrder("WB-2026-001", Supplier("Global Logistics LLC", "7709876543"), datetime(2026, 12, 20))
        self.store_order = StoreOrder("buyer@example.com", "Невский пр., 44", [
            OrderItem("Беспроводная мышь", 3200.0, 1),
            OrderItem("USB-C хаб", 2800.0, 2)
        ])

        self._build_ui()

    def _build_ui(self):
        main_notebook = ttk.Notebook(self)
        main_notebook.pack(fill="both", expand=True, padx=10, pady=10)

        car_tab = ttk.Frame(main_notebook)
        person_tab = ttk.Frame(main_notebook)
        order_tab = ttk.Frame(main_notebook)

        main_notebook.add(car_tab, text="1. Машина")
        main_notebook.add(person_tab, text="2. Человек")
        main_notebook.add(order_tab, text="3. Заказ")

        self._build_car_tabs(car_tab)
        self._build_person_tabs(person_tab)
        self._build_order_tabs(order_tab)

    def _build_car_tabs(self, parent):
        nb = ttk.Notebook(parent)
        nb.pack(fill="both", expand=True, padx=8, pady=8)

        f_race = ttk.Frame(nb, padding=12)
        f_nav = ttk.Frame(nb, padding=12)
        f_srv = ttk.Frame(nb, padding=12)
        nb.add(f_race, text="Гоночный симулятор")
        nb.add(f_nav, text="Навигатор")
        nb.add(f_srv, text="Автосервис")

        self.lbl_race = ttk.Label(f_race, font=("Arial", 11))
        self.lbl_race.pack(anchor="w", pady=8)

        ctrl_race = ttk.Frame(f_race)
        ctrl_race.pack(anchor="w", pady=6)
        ttk.Label(ctrl_race, text="Газ (0.0 - 1.0):").grid(row=0, column=0, padx=4)
        self.ent_throttle = ttk.Entry(ctrl_race, width=8)
        self.ent_throttle.insert(0, "0.8")
        self.ent_throttle.grid(row=0, column=1, padx=4)

        ttk.Button(ctrl_race, text="Газ (+2 сек)", command=self._race_accel).grid(row=0, column=2, padx=4)
        ttk.Button(ctrl_race, text="Тормоз", command=self._race_brake).grid(row=0, column=3, padx=4)
        ttk.Button(ctrl_race, text="Передача +", command=self._race_up).grid(row=0, column=4, padx=4)
        ttk.Button(ctrl_race, text="Передача -", command=self._race_down).grid(row=0, column=5, padx=4)
        self._refresh_race()

        self.lbl_nav = ttk.Label(f_nav, font=("Arial", 11))
        self.lbl_nav.pack(anchor="w", pady=8)

        ctrl_nav = ttk.Frame(f_nav)
        ctrl_nav.pack(anchor="w", pady=6)
        ttk.Label(ctrl_nav, text="Широта:").grid(row=0, column=0, padx=4)
        self.ent_lat = ttk.Entry(ctrl_nav, width=10)
        self.ent_lat.insert(0, "55.7600")
        self.ent_lat.grid(row=0, column=1, padx=4)

        ttk.Label(ctrl_nav, text="Долгота:").grid(row=0, column=2, padx=4)
        self.ent_lon = ttk.Entry(ctrl_nav, width=10)
        self.ent_lon.insert(0, "37.6200")
        self.ent_lon.grid(row=0, column=3, padx=4)

        ttk.Label(ctrl_nav, text="Скорость:").grid(row=0, column=4, padx=4)
        self.ent_nav_spd = ttk.Entry(ctrl_nav, width=8)
        self.ent_nav_spd.insert(0, "65")
        self.ent_nav_spd.grid(row=0, column=5, padx=4)
        ttk.Button(ctrl_nav, text="Обновить GPS", command=self._nav_update).grid(row=0, column=6, padx=6)

        bridge_row = ttk.Frame(f_nav)
        bridge_row.pack(anchor="w", pady=8)
        ttk.Label(bridge_row, text="Высота моста (м):").pack(side="left", padx=4)
        self.ent_bridge = ttk.Entry(bridge_row, width=8)
        self.ent_bridge.insert(0, "2.5")
        self.ent_bridge.pack(side="left", padx=4)
        ttk.Button(bridge_row, text="Проверить проезд", command=self._nav_bridge).pack(side="left", padx=6)
        self._refresh_nav()

        self.lbl_srv = ttk.Label(f_srv, font=("Arial", 11))
        self.lbl_srv.pack(anchor="w", pady=6)

        row_m = ttk.Frame(f_srv)
        row_m.pack(anchor="w", pady=4)
        ttk.Label(row_m, text="Новый пробег:").pack(side="left", padx=4)
        self.ent_mileage = ttk.Entry(row_m, width=10)
        self.ent_mileage.insert(0, "120500")
        self.ent_mileage.pack(side="left", padx=4)
        ttk.Button(row_m, text="Обновить пробег", command=self._srv_mileage).pack(side="left", padx=4)

        row_p = ttk.Frame(f_srv)
        row_p.pack(anchor="w", pady=4)
        ttk.Label(row_p, text="Артикул:").pack(side="left", padx=2)
        self.ent_part_art = ttk.Entry(row_p, width=10)
        self.ent_part_art.insert(0, "BRK-01")
        self.ent_part_art.pack(side="left", padx=2)

        ttk.Label(row_p, text="Запчасть:").pack(side="left", padx=2)
        self.ent_part_name = ttk.Entry(row_p, width=18)
        self.ent_part_name.insert(0, "Тормозные колодки")
        self.ent_part_name.pack(side="left", padx=2)

        ttk.Label(row_p, text="Цена:").pack(side="left", padx=2)
        self.ent_part_price = ttk.Entry(row_p, width=10)
        self.ent_part_price.insert(0, "4500")
        self.ent_part_price.pack(side="left", padx=2)
        ttk.Button(row_p, text="Установить", command=self._srv_add_part).pack(side="left", padx=4)

        self.txt_srv = tk.Text(f_srv, height=8, width=70, state="disabled")
        self.txt_srv.pack(anchor="w", pady=8)
        self._refresh_srv()

    def _build_person_tabs(self, parent):
        nb = ttk.Notebook(parent)
        nb.pack(fill="both", expand=True, padx=8, pady=8)

        f_pol = ttk.Frame(nb, padding=12)
        f_hr = ttk.Frame(nb, padding=12)
        f_eco = ttk.Frame(nb, padding=12)
        nb.add(f_pol, text="Полицейская сводка")
        nb.add(f_hr, text="Отдел кадров")
        nb.add(f_eco, text="Пользователь магазина")

        self.lbl_pol = ttk.Label(f_pol, font=("Arial", 11))
        self.lbl_pol.pack(anchor="w", pady=6)

        row_st = ttk.Frame(f_pol)
        row_st.pack(anchor="w", pady=4)
        ttk.Label(row_st, text="Статус:").pack(side="left", padx=4)
        self.cmb_pol_status = ttk.Combobox(row_st, values=[s.value for s in PersonStatus], state="readonly", width=18)
        self.cmb_pol_status.set(self.police_person.status.value)
        self.cmb_pol_status.pack(side="left", padx=4)
        ttk.Button(row_st, text="Изменить статус", command=self._pol_status).pack(side="left", padx=4)

        row_rec = ttk.Frame(f_pol)
        row_rec.pack(anchor="w", pady=4)
        ttk.Label(row_rec, text="Запись в дело:").pack(side="left", padx=4)
        self.ent_pol_rec = ttk.Entry(row_rec, width=36)
        self.ent_pol_rec.insert(0, "Задержан у центрального вокзала")
        self.ent_pol_rec.pack(side="left", padx=4)
        ttk.Button(row_rec, text="Добавить запись", command=self._pol_add_rec).pack(side="left", padx=4)

        self.txt_pol = tk.Text(f_pol, height=8, width=70, state="disabled")
        self.txt_pol.pack(anchor="w", pady=8)
        self._refresh_pol()

        self.lbl_hr = ttk.Label(f_hr, font=("Arial", 11))
        self.lbl_hr.pack(anchor="w", pady=8)

        row_pr = ttk.Frame(f_hr)
        row_pr.pack(anchor="w", pady=4)
        ttk.Label(row_pr, text="Новая должность:").pack(side="left", padx=4)
        self.ent_hr_pos = ttk.Entry(row_pr, width=20)
        self.ent_hr_pos.insert(0, "Middle Developer")
        self.ent_hr_pos.pack(side="left", padx=4)

        ttk.Label(row_pr, text="Оклад:").pack(side="left", padx=4)
        self.ent_hr_sal = ttk.Entry(row_pr, width=10)
        self.ent_hr_sal.insert(0, "150000")
        self.ent_hr_sal.pack(side="left", padx=4)
        ttk.Button(row_pr, text="Повысить", command=self._hr_promote).pack(side="left", padx=4)

        row_vac = ttk.Frame(f_hr)
        row_vac.pack(anchor="w", pady=6)
        ttk.Label(row_vac, text="Дней отпуска:").pack(side="left", padx=4)
        self.ent_hr_vac = ttk.Entry(row_vac, width=8)
        self.ent_hr_vac.insert(0, "14")
        self.ent_hr_vac.pack(side="left", padx=4)
        ttk.Button(row_vac, text="Оформить отпуск", command=self._hr_vacation).pack(side="left", padx=4)
        self._refresh_hr()

        self.lbl_eco = ttk.Label(f_eco, font=("Arial", 11))
        self.lbl_eco.pack(anchor="w", pady=6)

        row_cart = ttk.Frame(f_eco)
        row_cart.pack(anchor="w", pady=4)
        ttk.Label(row_cart, text="ID:").pack(side="left", padx=2)
        self.ent_eco_id = ttk.Entry(row_cart, width=8)
        self.ent_eco_id.insert(0, "SKU-1")
        self.ent_eco_id.pack(side="left", padx=2)

        ttk.Label(row_cart, text="Товар:").pack(side="left", padx=2)
        self.ent_eco_name = ttk.Entry(row_cart, width=20)
        self.ent_eco_name.insert(0, "Клавиатура")
        self.ent_eco_name.pack(side="left", padx=2)

        ttk.Label(row_cart, text="Цена:").pack(side="left", padx=2)
        self.ent_eco_price = ttk.Entry(row_cart, width=8)
        self.ent_eco_price.insert(0, "7500")
        self.ent_eco_price.pack(side="left", padx=2)

        ttk.Label(row_cart, text="Кол-во:").pack(side="left", padx=2)
        self.ent_eco_qty = ttk.Entry(row_cart, width=5)
        self.ent_eco_qty.insert(0, "1")
        self.ent_eco_qty.pack(side="left", padx=2)
        ttk.Button(row_cart, text="В корзину", command=self._eco_add).pack(side="left", padx=4)

        row_bon = ttk.Frame(f_eco)
        row_bon.pack(anchor="w", pady=4)
        ttk.Button(row_bon, text="Начислить +350 бонусов", command=self._eco_bonus).pack(side="left", padx=4)

        self.txt_eco = tk.Text(f_eco, height=8, width=70, state="disabled")
        self.txt_eco.pack(anchor="w", pady=8)
        self._refresh_eco()

    def _build_order_tabs(self, parent):
        nb = ttk.Notebook(parent)
        nb.pack(fill="both", expand=True, padx=8, pady=8)

        f_taxi = ttk.Frame(nb, padding=12)
        f_log = ttk.Frame(nb, padding=12)
        f_shop = ttk.Frame(nb, padding=12)
        nb.add(f_taxi, text="Заказ такси")
        nb.add(f_log, text="Логистика (склад)")
        nb.add(f_shop, text="Интернет-магазин")

        grid_t = ttk.Frame(f_taxi)
        grid_t.pack(anchor="w", pady=4)
        ttk.Label(grid_t, text="Откуда:").grid(row=0, column=0, padx=4, pady=3, sticky="e")
        self.ent_tx_from = ttk.Entry(grid_t, width=25)
        self.ent_tx_from.insert(0, "ул. Ленина, 1")
        self.ent_tx_from.grid(row=0, column=1, padx=4, pady=3)

        ttk.Label(grid_t, text="Куда:").grid(row=1, column=0, padx=4, pady=3, sticky="e")
        self.ent_tx_to = ttk.Entry(grid_t, width=25)
        self.ent_tx_to.insert(0, "ул. Гагарина, 25")
        self.ent_tx_to.grid(row=1, column=1, padx=4, pady=3)

        ttk.Label(grid_t, text="Дистанция (км):").grid(row=2, column=0, padx=4, pady=3, sticky="e")
        self.ent_tx_km = ttk.Entry(grid_t, width=10)
        self.ent_tx_km.insert(0, "12.4")
        self.ent_tx_km.grid(row=2, column=1, padx=4, pady=3, sticky="w")

        ttk.Label(grid_t, text="Тариф:").grid(row=3, column=0, padx=4, pady=3, sticky="e")
        self.cmb_tx_tariff = ttk.Combobox(grid_t, values=["Эконом (100 + 18/км)", "Комфорт (150 + 25/км)"], state="readonly", width=22)
        self.cmb_tx_tariff.current(1)
        self.cmb_tx_tariff.grid(row=3, column=1, padx=4, pady=3, sticky="w")

        btn_t = ttk.Frame(f_taxi)
        btn_t.pack(anchor="w", pady=6)
        ttk.Button(btn_t, text="Создать и рассчитать", command=self._taxi_create).pack(side="left", padx=4)
        ttk.Button(btn_t, text="Завершить поездку", command=self._taxi_complete).pack(side="left", padx=4)

        self.lbl_taxi = ttk.Label(f_taxi, text="Заказ ещё не создан.", font=("Arial", 11))
        self.lbl_taxi.pack(anchor="w", pady=8)

        self.lbl_log = ttk.Label(f_log, font=("Arial", 11))
        self.lbl_log.pack(anchor="w", pady=6)

        row_lg = ttk.Frame(f_log)
        row_lg.pack(anchor="w", pady=4)
        ttk.Label(row_lg, text="SKU:").pack(side="left", padx=2)
        self.ent_lg_sku = ttk.Entry(row_lg, width=10)
        self.ent_lg_sku.insert(0, "BOX-500")
        self.ent_lg_sku.pack(side="left", padx=2)

        ttk.Label(row_lg, text="Кол-во:").pack(side="left", padx=2)
        self.ent_lg_qty = ttk.Entry(row_lg, width=8)
        self.ent_lg_qty.insert(0, "50")
        self.ent_lg_qty.pack(side="left", padx=2)

        ttk.Label(row_lg, text="Вес 1 шт (кг):").pack(side="left", padx=2)
        self.ent_lg_wt = ttk.Entry(row_lg, width=8)
        self.ent_lg_wt.insert(0, "12.5")
        self.ent_lg_wt.pack(side="left", padx=2)
        ttk.Button(row_lg, text="Добавить партию", command=self._log_add).pack(side="left", padx=4)
        ttk.Button(row_lg, text="Принять на склад", command=self._log_confirm).pack(side="left", padx=4)

        self.txt_log = tk.Text(f_log, height=8, width=70, state="disabled")
        self.txt_log.pack(anchor="w", pady=8)
        self._refresh_log()

        self.lbl_shop = ttk.Label(f_shop, font=("Arial", 11))
        self.lbl_shop.pack(anchor="w", pady=6)

        self.txt_shop = tk.Text(f_shop, height=7, width=70, state="disabled")
        self.txt_shop.pack(anchor="w", pady=6)

        ttk.Button(f_shop, text="Оплатить картой (4276 **** 1234)", command=self._shop_pay).pack(anchor="w", pady=6)
        self._refresh_shop()

    def _set_text(self, widget: tk.Text, content: str):
        widget.config(state="normal")
        widget.delete("1.0", tk.END)
        widget.insert(tk.END, content)
        widget.config(state="disabled")

    def _refresh_race(self):
        c = self.racing_car
        self.lbl_race.config(
            text=f"Болид: {c.name} | Вес: {c.weight_kg} кг\n"
                 f"Скорость: {c.current_speed_kmh:.2f} км/ч | Передача: {c.current_gear} | "
                 f"Обороты: {c.current_rpm:.0f} RPM | Износ шин: {c.tire_wear_percent:.2f}%"
        )

    def _race_accel(self):
        try:
            thr = float(self.ent_throttle.get())
            self.racing_car.accelerate(thr, 2.0)
            self._refresh_race()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректное число для газа.")

    def _race_brake(self):
        self.racing_car.brake(25.0, 1.5)
        self._refresh_race()

    def _race_up(self):
        self.racing_car.shift_up()
        self._refresh_race()

    def _race_down(self):
        self.racing_car.shift_down()
        self._refresh_race()

    def _refresh_nav(self):
        c = self.nav_car
        self.lbl_nav.config(
            text=f"Госномер: {c.license_plate} | Высота: {c.dimensions.height_meters} м | Масса: {c.dimensions.weight_tons} т\n"
                 f"Координаты: ({c.current_location.latitude}, {c.current_location.longitude}) | Скорость: {c.current_speed_kmh} км/ч"
        )

    def _nav_update(self):
        try:
            lat = float(self.ent_lat.get())
            lon = float(self.ent_lon.get())
            spd = float(self.ent_nav_spd.get())
            self.nav_car.update_telemetry(GeoCoordinate(lat, lon), spd)
            self._refresh_nav()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректные координаты и скорость.")

    def _nav_bridge(self):
        try:
            h = float(self.ent_bridge.get())
            ok = self.nav_car.can_pass_under_bridge(h)
            msg = "Проезд разрешён!" if ok else "Внимание: машина не пройдёт по высоте!"
            messagebox.showinfo("Проверка габаритов", msg)
        except ValueError:
            messagebox.showerror("Ошибка", "Введите высоту моста числом.")

    def _refresh_srv(self):
        c = self.service_car
        self.lbl_srv.config(
            text=f"Авто: {c.brand_and_model} (VIN: {c.vin}) | Пробег: {c.mileage_km} км | Итого за детали: {c.calculate_parts_total_cost():.2f} руб."
        )
        lines = [f"- [{p.article_number}] {p.name}: {p.price:.2f} руб." for p in c.replaced_parts]
        self._set_text(self.txt_srv, "\n".join(lines) if lines else "Запчасти ещё не устанавливались.")

    def _srv_mileage(self):
        try:
            m = int(self.ent_mileage.get())
            if m < self.service_car.mileage_km:
                messagebox.showwarning("Предупреждение", "Новый пробег не может быть меньше текущего.")
                return
            self.service_car.update_mileage(m)
            self._refresh_srv()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целый пробег.")

    def _srv_add_part(self):
        try:
            art = self.ent_part_art.get().strip()
            name = self.ent_part_name.get().strip()
            price = float(self.ent_part_price.get())
            self.service_car.install_part(ServicePart(art, name, price))
            self._refresh_srv()
        except ValueError:
            messagebox.showerror("Ошибка", "Проверьте цену запчасти.")

    def _refresh_pol(self):
        p = self.police_person
        self.lbl_pol.config(
            text=f"ФИО: {p.full_name} | Паспорт: {p.passport_id} | Статус: {p.status.value}\n"
                 f"Приметы: рост {p.traits.height_cm} см, глаза {p.traits.eye_color}, {p.traits.distinguishing_marks}"
        )
        self._set_text(self.txt_pol, "\n".join(p.case_records) if p.case_records else "Записей по делу пока нет.")

    def _pol_status(self):
        selected = self.cmb_pol_status.get()
        for st in PersonStatus:
            if st.value == selected:
                self.police_person.change_status(st)
                break
        self._refresh_pol()

    def _pol_add_rec(self):
        rec = self.ent_pol_rec.get().strip()
        if rec:
            self.police_person.add_case_record(rec)
            self._refresh_pol()

    def _refresh_hr(self):
        e = self.employee
        self.lbl_hr.config(
            text=f"Сотрудник: {e.full_name} | ИНН: {e.tax_id}\n"
                 f"Должность: {e.position.title} | Оклад: {e.position.base_salary:.2f} руб.\n"
                 f"Остаток отпуска: {e.remaining_vacation_days} дн."
        )

    def _hr_promote(self):
        try:
            title = self.ent_hr_pos.get().strip()
            sal = float(self.ent_hr_sal.get())
            self.employee.promote(Position(title, sal))
            self._refresh_hr()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректный оклад.")

    def _hr_vacation(self):
        try:
            days = int(self.ent_hr_vac.get())
            if not self.employee.take_vacation(days):
                messagebox.showwarning("Отпуск", "Недостаточно дней отпуска или некорректное число.")
            self._refresh_hr()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целое число дней.")

    def _refresh_eco(self):
        c = self.customer
        addr = f"{c.default_address.city}, {c.default_address.street}, {c.default_address.building}" if c.default_address else "не указан"
        self.lbl_eco.config(
            text=f"Email: {c.email} | Бонусы: {c.bonus_points:.0f} | Адрес: {addr}"
        )
        lines = [f"- [{i.product_id}] {i.product_name}: {i.quantity} шт. x {i.unit_price:.2f} руб." for i in c.cart]
        self._set_text(self.txt_eco, "\n".join(lines) if lines else "Корзина пуста.")

    def _eco_add(self):
        try:
            pid = self.ent_eco_id.get().strip()
            name = self.ent_eco_name.get().strip()
            price = float(self.ent_eco_price.get())
            qty = int(self.ent_eco_qty.get())
            self.customer.add_to_cart(CartItem(pid, name, price, qty))
            self._refresh_eco()
        except ValueError:
            messagebox.showerror("Ошибка", "Проверьте цену и количество.")

    def _eco_bonus(self):
        self.customer.add_bonus_points(350)
        self._refresh_eco()

    def _taxi_create(self):
        try:
            km = float(self.ent_tx_km.get())
            tariff = Tariff("Эконом", 100.0, 18.0) if self.cmb_tx_tariff.current() == 0 else Tariff("Комфорт", 150.0, 25.0)
            self.taxi_order = TaxiOrder(self.ent_tx_from.get(), self.ent_tx_to.get(), km, tariff)
            self._refresh_taxi()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите дистанцию числом.")

    def _taxi_complete(self):
        if self.taxi_order:
            self.taxi_order.complete_ride()
            self._refresh_taxi()

    def _refresh_taxi(self):
        o = self.taxi_order
        if not o:
            return
        status = "Завершена" if o.is_completed else "В процессе"
        self.lbl_taxi.config(
            text=f"Маршрут: {o.pickup_address} -> {o.destination_address} ({o.distance_km} км)\n"
                 f"Тариф: {o.selected_tariff.name} | Стоимость: {o.calculate_cost():.2f} руб. | Статус: {status}"
        )

    def _refresh_log(self):
        o = self.supply_order
        st = "Принят на склад" if o.is_received else "Ожидается"
        self.lbl_log.config(
            text=f"Накладная: {o.waybill_number} | Поставщик: {o.supplier.company_name}\n"
                 f"Общий вес: {o.calculate_total_weight_kg():.2f} кг | Статус: {st}"
        )
        lines = [f"- SKU {i.sku}: {i.expected_quantity} шт. (принято: {i.accepted_quantity}), вес 1 шт: {i.unit_weight_kg} кг" for i in o.items]
        self._set_text(self.txt_log, "\n".join(lines) if lines else "Позиции поставки ещё не добавлены.")

    def _log_add(self):
        try:
            sku = self.ent_lg_sku.get().strip()
            qty = int(self.ent_lg_qty.get())
            wt = float(self.ent_lg_wt.get())
            item = SupplyBatchItem(sku, qty, wt)
            item.accept_quantity(qty)
            self.supply_order.add_batch_item(item)
            self._refresh_log()
        except ValueError:
            messagebox.showerror("Ошибка", "Проверьте количество и вес.")

    def _log_confirm(self):
        self.supply_order.confirm_warehouse_receipt()
        self._refresh_log()

    def _refresh_shop(self):
        o = self.store_order
        st = "ОПЛАЧЕН" if o.is_paid else "ОЖИДАЕТ ОПЛАТЫ"
        self.lbl_shop.config(
            text=f"Покупатель: {o.customer_email} | Доставка: {o.delivery_address}\n"
                 f"Сумма заказа: {o.get_total_amount():.2f} руб. | Статус: {st}"
        )
        lines = [f"- {i.product_name}: {i.count} шт. x {i.price:.2f} руб." for i in o.items]
        self._set_text(self.txt_shop, "\n".join(lines))

    def _shop_pay(self):
        if self.store_order.pay(CardPayment("4276 **** **** 1234")):
            messagebox.showinfo("Оплата", "Заказ успешно оплачен!")
            self._refresh_shop()
        else:
            messagebox.showinfo("Оплата", "Заказ уже оплачен.")


if __name__ == "__main__":
    app = Lab3App()
    app.mainloop()
