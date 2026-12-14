import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime

# настройки

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

SPECIALISTS_FILE = f"{DATA_DIR}/specialists.csv"
ORDERS_FILE = f"{DATA_DIR}/orders.csv"

BG = "#F3F5FA"
NAVY = "#172554"
BLUE = "#3156D3"
WHITE = "#FFFFFF"

CATEGORIES = [
    "Сантехника",
    "Электрика",
    "Клининг",
    "Ремонт",
    "Сборка мебели",
    "Установка окон и натяжных потолков",
    "Мелкий ремонт",
    "Ремонт ПК"
]

STATUSES = [
    "Новый",
    "Подтверждён",
    "В работе",
    "Завершён",
    "Отменён"
]

SPECIALIST_FIELDS = [
    "id", "name", "category", "phone",
    "city", "district", "price", "rating",
    "experience", "description"
]

ORDER_FIELDS = [
    "id", "client", "phone", "address",
    "service", "specialist", "date",
    "time", "price", "payment",
    "comment", "status"
]



# CSV

def load_data(filename):
    if not os.path.exists(filename):
        return []

    try:
        with open(filename, "r", encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    except (OSError, csv.Error):
        return []


def save_data(filename, fields, data):
    try:
        with open(filename, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(data)
    except OSError as error:
        messagebox.showerror("Ошибка", str(error))


def money(value):
    return f"{float(value):,.0f} ₸".replace(",", " ")


# приложение
ORDER_FIELDS = [
    "id", "client", "phone", "address",
    "service", "specialist", "date",
    "time", "price", "payment",
    "comment", "status"
]


class KomekApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Komek.kz | Бытовые услуги")
        self.root.geometry("1200x750")
        self.root.minsize(1000, 650)
        self.root.configure(bg=BG)

        self.specialists = load_data(SPECIALISTS_FILE)
        self.orders = load_data(ORDERS_FILE)

        if not self.specialists:
            self.specialists = [
                {
                    "id": "SP-001",
                    "name": "Олжас",
                    "category": "Сантехника",
                    "phone": "+7 700 111 22 33",
                    "city": "Астана",
                    "district": "Есильский",
                    "price": "5000",
                    "rating": "4.9",
                    "experience": "8 лет",
                    "description": "Установка смесителей и ремонт сантехники."
                },

                {
                    "id": "SP-002",
                    "name": "Данияр",
                    "category": "Электрика",
                    "phone": "+7 701 222 33 44",
                    "city": "Астана",
                    "district": "Алматинский",
                    "price": "6000",
                    "rating": "4.8",
                    "experience": "6 лет",
                    "description": "Ремонт розеток и электропроводки."
                },
                {
                    "id": "SP-003",
                    "name": "Алия",
                    "category": "Клининг",
                    "phone": "+7 702 333 44 55",
                    "city": "Астана",
                    "district": "Сарыаркинский",
                    "price": "7000",
                    "rating": "5.0",
                    "experience": "5 лет",
                    "description": "Генеральная уборка."
                },
                {
                    "id": "SP-004",
                    "name": "Ерлан",
                    "category": "Сборка мебели",
                    "phone": "+7 705 444 55 66",
                    "city": "Астана",
                    "district": "Есильский",
                    "price": "5500",
                    "rating": "4.7",
                    "experience": "7 лет",
                    "description": "Сборка шкафов, кроватей и столов."
                },
                {
                    "id": "SP-005",
                    "name": "Алдияр",
                    "category": "Ремонт",
                    "phone": "+7 707 555 66 77",
                    "city": "Астана",
                    "district": "Байконурский",
                    "price": "9000",
                    "rating": "4.9",
                    "experience": "10 лет",
                    "description": "Покраска, обои и ремонт помещений."
                }
            ]

            self.save_specialists()

        self.setup_style()
        self.create_interface()
        self.show_home()

    # дизайн

    def setup_style(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#243047",
            rowheight=30,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#E8EDFA",
            foreground=NAVY,
            font=("Segoe UI", 10, "bold")
        )

        style.configure(
            "TCombobox",
            padding=7
        )

    def create_button(self, parent, text, command, primary=True):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=BLUE if primary else "#E5EAF5",
            fg="white" if primary else NAVY,
            activebackground="#2445B7",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=14,
            pady=9
        )

    def create_interface(self):

        header = tk.Frame(self.root, bg=NAVY, height=75)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="✦ Komek.kz",
            bg=NAVY,
            fg="white",
            font=("Segoe UI", 23, "bold")
        ).pack(side="left", padx=25)

        tk.Label(
            header,
            text="Платформа бытовых услуг",
            bg=NAVY,
            fg="#CBD5E1",
            font=("Segoe UI", 11)
        ).pack(side="left")

        self.sidebar = tk.Frame(self.root, bg="#1E293B", width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="ГЛАВНОЕ МЕНЮ",
            bg="#1E293B",
            fg="#94A3B8",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=20, pady=25)

        menu = [
            ("⌂  Главная", self.show_home),
            ("⌕  Поиск специалистов", self.show_search),
            ("＋  Заказать услугу", self.show_order),
            ("▤  Мои заказы", self.show_orders),
            ("♙  Специалисты", self.show_specialists),
            ("▥  Статистика", self.show_statistics)
        ]

        for text, command in menu:

            tk.Button(
                self.sidebar,
                text=text,
                command=command,
                bg="#1E293B",
                fg="white",
                activebackground="#334155",
                activeforeground="white",
                font=("Segoe UI", 10),
                relief="flat",
                anchor="w",
                padx=20,
                pady=14
            ).pack(fill="x", padx=8, pady=3)

        self.content = tk.Frame(self.root, bg=BG)
        self.content.pack(side="left", fill="both", expand=True)

    def clear(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    def page_title(self, title, subtitle):

        tk.Label(
            self.content,
            text=title,
            bg=BG,
            fg=NAVY,
            font=("Segoe UI", 23, "bold")
        ).pack(anchor="w", padx=30, pady=(25, 5))

        tk.Label(
            self.content,
            text=subtitle,
            bg=BG,
            fg="#64748B",
            font=("Segoe UI", 10)
        ).pack(anchor="w", padx=30, pady=(0, 20))

    def save_specialists(self):
        save_data(SPECIALISTS_FILE, SPECIALIST_FIELDS, self.specialists)

    def save_orders(self):
        save_data(ORDERS_FILE, ORDER_FIELDS, self.orders)

    # заглавная страница

    def show_home(self):

        self.clear()

        self.page_title(
            "Добро пожаловать в Komek.kz",
            "Мы предоставляем все бытовые услуги, чтобы позаботиться о вашем комфорте и времени."
        )

        hero = tk.Frame(
            self.content,
            bg=BLUE,
            padx=30,
            pady=35
        )
        hero.pack(fill="x", padx=30)

        tk.Label(
            hero,
            text="Домашние задачи —\nбез лишних хлопот!",
            bg=BLUE,
            fg="white",
            font=("Segoe UI", 26, "bold"),
            justify="left"
        ).pack(anchor="w")

        tk.Label(
            hero,
            text="Найдите подходящего специалиста и закажите услугу.",
            bg=BLUE,
            fg="#E0E7FF",
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=12)

        self.create_button(
            hero,
            "Найти специалиста →",
            self.show_search
        ).pack(anchor="w", pady=8)

        stats = tk.Frame(self.content, bg=BG)
        stats.pack(fill="x", padx=25, pady=25)

        cards = [
            ("Специалисты", len(self.specialists)),
            ("Всего заказов", len(self.orders)),
            ("Завершено", sum(
                o["status"] == "Завершён"
                for o in self.orders
            ))
        ]

        for title, number in cards:

            card = tk.Frame(
                stats,
                bg="white",
                padx=25,
                pady=20,
                highlightbackground="#E2E8F0",
                highlightthickness=1
            )
            card.pack(side="left", expand=True, fill="x", padx=7)

            tk.Label(
                card,
                text=number,
                bg="white",
                fg=BLUE,
                font=("Segoe UI", 25, "bold")
            ).pack(anchor="w")

            tk.Label(
                card,
                text=title,
                bg="white",
                fg="#64748B",
                font=("Segoe UI", 10)
            ).pack(anchor="w")

        tk.Label(
            self.content,
            text="Популярные услуги",
            bg=BG,
            fg=NAVY,
            font=("Segoe UI", 15, "bold")
        ).pack(anchor="w", padx=30)

        for category in CATEGORIES[:5]:

            tk.Label(
                self.content,
                text="✦  " + category,
                bg="white",
                fg="#334155",
                font=("Segoe UI", 11),
                padx=15,
                pady=9
            ).pack(fill="x", padx=30, pady=3)

    # поисковая система

    def show_search(self):

        self.clear()

        self.page_title(
            "Поиск специалистов",
            "Найдите мастера по имени или категории."
        )

        panel = tk.Frame(self.content, bg="white", padx=15, pady=15)
        panel.pack(fill="x", padx=30)

        self.search_var = tk.StringVar()
        self.filter_var = tk.StringVar(value="Все категории")

        tk.Label(panel, text="Поиск:", bg="white").pack(side="left")

        ttk.Entry(
            panel,
            textvariable=self.search_var,
            width=25
        ).pack(side="left", padx=8)

        ttk.Combobox(
            panel,
            textvariable=self.filter_var,
            values=["Все категории"] + CATEGORIES,
            state="readonly",
            width=23
        ).pack(side="left", padx=8)

        self.create_button(
            panel,
            "Найти",
            self.refresh_search
        ).pack(side="left", padx=5)

        self.create_button(
            panel,
            "Сбросить",
            self.reset_search,
            False
        ).pack(side="left")

        columns = (
            "id", "name", "category",
            "city", "price", "rating"
        )

        self.search_tree = ttk.Treeview(
            self.content,
            columns=columns,
            show="headings",
            height=14
        )

        headings = [
            "ID", "Имя", "Категория",
            "Город", "Цена от", "Рейтинг"
        ]

        for col, heading in zip(columns, headings):
            self.search_tree.heading(col, text=heading)
            self.search_tree.column(col, width=140)

        self.search_tree.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        self.search_tree.bind(
            "<Double-1>",
            lambda e: self.select_specialist()
        )

        self.refresh_search()

    def refresh_search(self):

        for item in self.search_tree.get_children():
            self.search_tree.delete(item)

        term = self.search_var.get().lower()
        category = self.filter_var.get()

        for s in self.specialists:

            if term and term not in " ".join(s.values()).lower():
                continue

            if category != "Все категории" and s["category"] != category:
                continue

            self.search_tree.insert(
                "",
                "end",
                values=(
                    s["id"],
                    s["name"],
                    s["category"],
                    s["city"],
                    money(s["price"]),
                    "★ " + s["rating"]
                )
            )

    def reset_search(self):

        self.search_var.set("")
        self.filter_var.set("Все категории")
        self.refresh_search()

    def select_specialist(self):

        selected = self.search_tree.selection()

        if not selected:
            return

        sid = self.search_tree.item(
            selected[0], "values"
        )[0]

        self.show_order(sid)

    # ================= ЗАКАЗ =================

    def show_order(self, selected_id=None):

        self.clear()

        self.page_title(
            "Оформление заказа",
            "Заполните форму для заказа услуги."
        )

        form = tk.Frame(
            self.content,
            bg="white",
            padx=25,
            pady=20
        )
        form.pack(fill="both", expand=True, padx=30, pady=10)

        self.client = tk.StringVar()
        self.phone = tk.StringVar()
        self.address = tk.StringVar()
        self.date = tk.StringVar(
            value=datetime.now().strftime("%d.%m.%Y")
        )
        self.time = tk.StringVar(value="10:00")
        self.payment = tk.StringVar(value="Наличные")

        def field(label, variable):

            tk.Label(
                form,
                text=label,
                bg="white",
                fg="#475569",
                font=("Segoe UI", 10)
            ).pack(anchor="w", pady=(8, 3))

            ttk.Entry(
                form,
                textvariable=variable,
                width=55
            ).pack(anchor="w")

        field("ФИО клиента", self.client)
        field("Номер телефона", self.phone)
        field("Адрес", self.address)
        field("Дата (ДД.ММ.ГГГГ)", self.date)
        field("Время", self.time)

        tk.Label(
            form,
            text="Выберите специалиста",
            bg="white",
            fg="#475569"
        ).pack(anchor="w", pady=(12, 4))

        available = [
            f'{s["id"]} — {s["name"]} ({s["category"]})'
            for s in self.specialists
        ]

        self.specialist_var = tk.StringVar()

        self.specialist_box = ttk.Combobox(
            form,
            textvariable=self.specialist_var,
            values=available,
            state="readonly",
            width=53
        )
        self.specialist_box.pack(anchor="w")

        if selected_id:
            for value in available:
                if value.startswith(selected_id):
                    self.specialist_var.set(value)
                    break

        elif available:
            self.specialist_var.set(available[0])

        tk.Label(
            form,
            text="Способ оплаты",
            bg="white",
            fg="#475569"
        ).pack(anchor="w", pady=(12, 4))

        ttk.Combobox(
            form,
            textvariable=self.payment,
            values=[
                "Наличные",
                "Банковская карта",
                "Перевод",
                "Оплата при получении"
            ],
            state="readonly",
            width=53
        ).pack(anchor="w")

        tk.Label(
            form,
            text="Комментарий к заказу",
            bg="white"
        ).pack(anchor="w", pady=(10, 4))

        self.comment = tk.Text(
            form,
            height=3,
            width=55
        )
        self.comment.pack(anchor="w")

        self.create_button(
            form,
            "✓  Оформить заказ",
            self.create_order
        ).pack(anchor="w", pady=18)

    def create_order(self):

        if not all([
            self.client.get().strip(),
            self.phone.get().strip(),
            self.address.get().strip(),
            self.specialist_var.get()
        ]):
            messagebox.showerror(
                "Ошибка",
                "Заполните все обязательные поля."
            )
            return

        if len(self.phone.get().strip()) < 7:
            messagebox.showerror("Ошибка", "Проверьте номер телефона.")
            return

        try:
            datetime.strptime(self.date.get(), "%d.%m.%Y")
        except ValueError:
            messagebox.showerror(
                "Ошибка",
                "Введите дату в формате ДД.ММ.ГГГГ."
            )
            return

        sid = self.specialist_var.get().split(" — ")[0]

        specialist = next(
            (s for s in self.specialists if s["id"] == sid),
            None
        )

        if not specialist:
            messagebox.showerror("Ошибка", "Специалист не найден.")
            return

        order_id = f"ORD-{len(self.orders) + 1:04d}"

        order = {
            "id": order_id,
            "client": self.client.get(),
            "phone": self.phone.get(),
            "address": self.address.get(),
            "service": specialist["category"],
            "specialist": specialist["name"],
            "date": self.date.get(),
            "time": self.time.get(),
            "price": specialist["price"],
            "payment": self.payment.get(),
            "comment": self.comment.get("1.0", "end").strip(),
            "status": "Новый"
        }

        self.orders.append(order)
        self.save_orders()

        messagebox.showinfo(
            "Успешно!",
            f"Заказ {order_id} оформлен!\n"
            f"Специалист: {specialist['name']}\n"
            f"Стоимость: {money(specialist['price'])}"
        )

        self.show_orders()

    # мои заказы

    def show_orders(self):

        self.clear()

        self.page_title(
            "Мои заказы",
            "Просмотр и управление оформленными заказами."
        )

        panel = tk.Frame(self.content, bg="white", padx=12, pady=12)
        panel.pack(fill="both", expand=True, padx=30, pady=10)

        columns = (
            "id", "client", "service",
            "specialist", "date", "price", "status"
        )

        self.orders_tree = ttk.Treeview(
            panel,
            columns=columns,
            show="headings"
        )

        headers = [
            "Номер", "Клиент", "Услуга",
            "Специалист", "Дата", "Цена", "Статус"
        ]

        for c, h in zip(columns, headers):
            self.orders_tree.heading(c, text=h)
            self.orders_tree.column(c, width=130)

        self.orders_tree.pack(fill="both", expand=True)

        for o in self.orders:

            self.orders_tree.insert(
                "",
                "end",
                values=(
                    o["id"],
                    o["client"],
                    o["service"],
                    o["specialist"],
                    o["date"],
                    money(o["price"]),
                    o["status"]
                )
            )

        buttons = tk.Frame(panel, bg="white")
        buttons.pack(fill="x", pady=12)

        self.create_button(
            buttons,
            "Изменить статус",
            self.change_status
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "Подробности",
            self.order_details,
            False
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "Отменить заказ",
            self.cancel_order,
            False
        ).pack(side="left", padx=5)

    def get_selected_order(self):

        selected = self.orders_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Внимание",
                "Выберите заказ."
            )
            return None

        oid = self.orders_tree.item(
            selected[0], "values"
        )[0]

        return next(
            (o for o in self.orders if o["id"] == oid),
            None
        )

    def change_status(self):

        order = self.get_selected_order()

        if not order:
            return

        win = tk.Toplevel(self.root)
        win.title("Статус заказа")
        win.geometry("350x200")
        win.configure(bg="white")

        tk.Label(
            win,
            text="Выберите новый статус",
            bg="white",
            font=("Segoe UI", 12, "bold")
        ).pack(pady=20)

        status = tk.StringVar(value=order["status"])

        ttk.Combobox(
            win,
            textvariable=status,
            values=STATUSES,
            state="readonly"
        ).pack()

        def save():

            order["status"] = status.get()
            self.save_orders()
            win.destroy()
            self.show_orders()

        self.create_button(
            win,
            "Сохранить",
            save
        ).pack(pady=20)

    def order_details(self):

        order = self.get_selected_order()

        if not order:
            return

        win = tk.Toplevel(self.root)
        win.title("Информация о заказе")
        win.geometry("450x450")
        win.configure(bg="white")

        tk.Label(
            win,
            text="Информация о заказе",
            bg="white",
            fg=NAVY,
            font=("Segoe UI", 17, "bold")
        ).pack(pady=15)

        for key, label in [
            ("id", "Номер"),
            ("client", "Клиент"),
            ("phone", "Телефон"),
            ("address", "Адрес"),
            ("service", "Услуга"),
            ("specialist", "Специалист"),
            ("date", "Дата"),
            ("time", "Время"),
            ("price", "Стоимость"),
            ("payment", "Оплата"),
            ("status", "Статус"),
            ("comment", "Комментарий")
        ]:

            value = order.get(key, "")

            if key == "price":
                value = money(value)

            tk.Label(
                win,
                text=f"{label}: {value}",
                bg="white",
                fg="#334155",
                font=("Segoe UI", 10),
                wraplength=400
            ).pack(anchor="w", padx=20, pady=4)

    def cancel_order(self):

        order = self.get_selected_order()

        if not order:
            return

        if order["status"] == "Завершён":
            messagebox.showwarning(
                "Ошибка",
                "Завершённый заказ нельзя отменить."
            )
            return

        if messagebox.askyesno(
            "Подтверждение",
            "Вы действительно хотите отменить заказ?"
        ):

            order["status"] = "Отменён"
            self.save_orders()
            self.show_orders()

    # ================= СПЕЦИАЛИСТЫ =================

    def show_specialists(self):

        self.clear()

        self.page_title(
            "Каталог специалистов",
            "Управление исполнителями платформы."
        )

        form = tk.Frame(self.content, bg="white", padx=15, pady=15)
        form.pack(fill="x", padx=30)

        self.sp_name = tk.StringVar()
        self.sp_phone = tk.StringVar()
        self.sp_price = tk.StringVar()
        self.sp_district = tk.StringVar()
        self.sp_category = tk.StringVar(value=CATEGORIES[0])

        fields = [
            ("Имя", self.sp_name),
            ("Телефон", self.sp_phone),
            ("Цена", self.sp_price),
            ("Район", self.sp_district)
        ]

        for label, var in fields:

            box = tk.Frame(form, bg="white")
            box.pack(side="left", padx=5)

            tk.Label(
                box,
                text=label,
                bg="white"
            ).pack(anchor="w")

            ttk.Entry(
                box,
                textvariable=var,
                width=15
            ).pack()

        box = tk.Frame(form, bg="white")
        box.pack(side="left", padx=5)

        tk.Label(
            box,
            text="Категория",
            bg="white"
        ).pack(anchor="w")

        ttk.Combobox(
            box,
            textvariable=self.sp_category,
            values=CATEGORIES,
            state="readonly",
            width=20
        ).pack()

        self.create_button(
            form,
            "Добавить",
            self.add_specialist
        ).pack(side="left", padx=10, pady=10)

        self.create_button(
            form,
            "Удалить",
            self.delete_specialist,
            False
        ).pack(side="left", padx=5)

        self.sp_tree = ttk.Treeview(
            self.content,
            columns=(
                "id", "name", "category",
                "phone", "city", "price"
            ),
            show="headings"
        )

        headers = [
            "ID", "Имя", "Категория",
            "Телефон", "Город", "Цена"
        ]

        for c, h in zip(
            self.sp_tree["columns"], headers
        ):
            self.sp_tree.heading(c, text=h)
            self.sp_tree.column(c, width=140)

        self.sp_tree.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        self.refresh_specialists()

    def refresh_specialists(self):

        for i in self.sp_tree.get_children():
            self.sp_tree.delete(i)

        for s in self.specialists:

            self.sp_tree.insert(
                "",
                "end",
                values=(
                    s["id"],
                    s["name"],
                    s["category"],
                    s["phone"],
                    s["city"],
                    money(s["price"])
                )
            )

    def add_specialist(self):

        name = self.sp_name.get().strip()
        phone = self.sp_phone.get().strip()
        district = self.sp_district.get().strip()

        try:
            price = float(self.sp_price.get())
        except ValueError:
            messagebox.showerror("Ошибка", "Введите правильную цену.")
            return

        if not name or not phone or not district or price <= 0:
            messagebox.showerror(
                "Ошибка",
                "Заполните все поля. Цена должна быть положительной."
            )
            return

        sid = f"SP-{len(self.specialists)+1:03d}"

        specialist = {
            "id": sid,
            "name": name,
            "category": self.sp_category.get(),
            "phone": phone,
            "city": "Астана",
            "district": district,
            "price": str(price),
            "rating": "5.0",
            "experience": "Не указан",
            "description": "Новый специалист."
        }

        self.specialists.append(specialist)
        self.save_specialists()

        messagebox.showinfo(
            "Успешно",
            "Специалист добавлен!"
        )

        self.show_specialists()

    def delete_specialist(self):

        selected = self.sp_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Внимание",
                "Выберите специалиста."
            )
            return

        sid = self.sp_tree.item(
            selected[0], "values"
        )[0]

        if messagebox.askyesno(
            "Подтверждение",
            "Удалить выбранного специалиста?"
        ):

            self.specialists = [
                s for s in self.specialists
                if s["id"] != sid
            ]

            self.save_specialists()
            self.show_specialists()

    # ================= СТАТИСТИКА (ИНФОГРАФИКА) =================

    def show_statistics(self):

        self.clear()

        self.page_title(
            "Статистика и аналитика",
            "Визуальные показатели работы платформы Komek.kz."
        )

        total_revenue = sum(
            float(o["price"])
            for o in self.orders
            if o["status"] != "Отменён"
        )

        completed = sum(
            o["status"] == "Завершён"
            for o in self.orders
        )

        # 1. Верхние KPI карточки
        kpi_frame = tk.Frame(self.content, bg=BG)
        kpi_frame.pack(fill="x", padx=25, pady=(0, 15))

        kpis = [
            ("Специалисты", str(len(self.specialists)), BLUE),
            ("Всего заказов", str(len(self.orders)), "#0F172A"),
            ("Завершено заказов", str(completed), "#10B981"),
            ("Общая выручка", money(total_revenue), "#8B5CF6")
        ]

        for title, val, color in kpis:
            card = tk.Frame(
                kpi_frame,
                bg="white",
                padx=20,
                pady=15,
                highlightbackground="#E2E8F0",
                highlightthickness=1
            )
            card.pack(side="left", expand=True, fill="x", padx=5)

            tk.Label(
                card,
                text=title,
                bg="white",
                fg="#64748B",
                font=("Segoe UI", 10)
            ).pack(anchor="w")

            tk.Label(
                card,
                text=val,
                bg="white",
                fg=color,
                font=("Segoe UI", 20, "bold")
            ).pack(anchor="w", pady=(4, 0))

        # 2. Контейнер для графиков
        charts_frame = tk.Frame(self.content, bg=BG)
        charts_frame.pack(fill="both", expand=True, padx=25, pady=(0, 20))

        # Левый блок: Кольцевая диаграмма статусов заказов
        left_card = tk.Frame(
            charts_frame,
            bg="white",
            padx=20,
            pady=15,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )
        left_card.pack(side="left", fill="both", expand=True, padx=5)

        tk.Label(
            left_card,
            text="Распределение заказов по статусам",
            bg="white",
            fg=NAVY,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", pady=(0, 10))

        donut_canvas = tk.Canvas(
            left_card,
            width=400,
            height=300,
            bg="white",
            highlightthickness=0
        )
        donut_canvas.pack(fill="both", expand=True)

        self.draw_status_donut(donut_canvas)

        # Правый блок: Столбчатая диаграмма специалистов по категориям
        right_card = tk.Frame(
            charts_frame,
            bg="white",
            padx=20,
            pady=15,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )
        right_card.pack(side="left", fill="both", expand=True, padx=5)

        tk.Label(
            right_card,
            text="Специалисты по категориям",
            bg="white",
            fg=NAVY,
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", pady=(0, 10))

        bar_canvas = tk.Canvas(
            right_card,
            width=440,
            height=300,
            bg="white",
            highlightthickness=0
        )
        bar_canvas.pack(fill="both", expand=True)

        self.draw_categories_bar(bar_canvas)

    def draw_status_donut(self, canvas):
        status_colors = {
            "Новый": "#3B82F6",
            "Подтверждён": "#8B5CF6",
            "В работе": "#F59E0B",
            "Завершён": "#10B981",
            "Отменён": "#EF4444"
        }

        counts = {st: 0 for st in STATUSES}
        for o in self.orders:
            st = o.get("status", "Новый")
            if st in counts:
                counts[st] += 1

        total = sum(counts.values())
        cx, cy, r = 125, 145, 95
        inner_r = 55

        if total == 0:
            # Заглушка, если заказов пока нет
            canvas.create_oval(
                cx - r, cy - r, cx + r, cy + r,
                fill="#E2E8F0", outline=""
            )
            canvas.create_oval(
                cx - inner_r, cy - inner_r, cx + inner_r, cy + inner_r,
                fill="white", outline=""
            )
            canvas.create_text(
                cx, cy, text="0\nзаказов",
                font=("Segoe UI", 11, "bold"), fill="#64748B"
            )
        else:
            start_angle = 90
            for st in STATUSES:
                val = counts[st]
                if val == 0:
                    continue
                extent = -(val / total) * 360

                # Если 100% в одном статусе, create_arc с 360 может не отрисовать заливку
                if abs(extent) >= 359.9:
                    canvas.create_oval(
                        cx - r, cy - r, cx + r, cy + r,
                        fill=status_colors[st], outline="white", width=2
                    )
                else:
                    canvas.create_arc(
                        cx - r, cy - r, cx + r, cy + r,
                        start=start_angle, extent=extent,
                        fill=status_colors[st], outline="white", width=2
                    )
                start_angle += extent

            # Вырезаем центр для эффекта кольца (Donut)
            canvas.create_oval(
                cx - inner_r, cy - inner_r, cx + inner_r, cy + inner_r,
                fill="white", outline=""
            )
            canvas.create_text(
                cx, cy, text=f"{total}\nвсего",
                font=("Segoe UI", 12, "bold"), fill=NAVY
            )

        # Легенда справа от диаграммы
        lx, ly = 250, 55
        for st in STATUSES:
            val = counts[st]
            pct = int((val / total) * 100) if total > 0 else 0
            color = status_colors[st]

            canvas.create_rectangle(
                lx, ly, lx + 14, ly + 14,
                fill=color, outline=""
            )
            canvas.create_text(
                lx + 22, ly + 7,
                text=f"{st}: {val} ({pct}%)",
                anchor="w",
                font=("Segoe UI", 10),
                fill="#334155"
            )
            ly += 34

    def draw_categories_bar(self, canvas):
        cat_counts = {}
        for s in self.specialists:
            cat = s.get("category", "Другое")
            cat_counts[cat] = cat_counts.get(cat, 0) + 1

        if not cat_counts:
            canvas.create_text(
                200, 140,
                text="Нет данных о специалистах",
                font=("Segoe UI", 11),
                fill="#64748B"
            )
            return

        # Берем категории, где есть специалисты (до 6 штук для аккуратного отображения)
        items = list(cat_counts.items())[:6]
        max_val = max(v for _, v in items) or 1

        bar_colors = ["#3156D3", "#0EA5E9", "#10B981", "#F59E0B", "#8B5CF6", "#EC4899"]

        start_x = 30
        base_y = 235
        max_height = 175
        bar_width = 42
        gap = 24

        # Горизонтальная ось
        canvas.create_line(
            20, base_y, 430, base_y,
            fill="#CBD5E1", width=2
        )

        for idx, (cat, count) in enumerate(items):
            x0 = start_x + idx * (bar_width + gap)
            x1 = x0 + bar_width
            bar_h = (count / max_val) * max_height
            y0 = base_y - bar_h

            color = bar_colors[idx % len(bar_colors)]

            # Столбец
            canvas.create_rectangle(
                x0, y0, x1, base_y,
                fill=color, outline=""
            )

            # Значение над столбцом
            canvas.create_text(
                (x0 + x1) / 2, y0 - 10,
                text=str(count),
                font=("Segoe UI", 10, "bold"),
                fill=NAVY
            )

            # Сокращенная подпись под столбцом
            short_name = cat if len(cat) <= 10 else cat[:9] + "."
            canvas.create_text(
                (x0 + x1) / 2, base_y + 16,
                text=short_name,
                font=("Segoe UI", 8),
                fill="#475569"
            )


#запуск

if __name__ == "__main__":

    root = tk.Tk()

    app = KomekApp(root)

    root.mainloop()