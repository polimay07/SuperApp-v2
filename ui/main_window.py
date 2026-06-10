import customtkinter as ctk
from utils.currency_tracker import CurrencyTrackerFrame
from utils.stub_utility_2 import StubUtility2Frame
from utils.stub_utility_3 import StubUtility3Frame
from utils.budget_manager import BudgetManagerFrame  # ← НОВОЕ


class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("SuperApp v1.1")
        self.geometry("1100x750")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Боковая панель
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(6, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar, text="SUPER APP", font=ctk.CTkFont(size=22, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=30)

        # Кнопки навигации
        ctk.CTkButton(self.sidebar, text="💱 Курсы валют", height=40,
                      command=lambda: self.show_frame("currency")).grid(row=1, column=0, padx=20, pady=8)

        ctk.CTkButton(self.sidebar, text=" Бюджет и накопления", height=40,
                      command=lambda: self.show_frame("budget")).grid(row=2, column=0, padx=20, pady=8)  # ← НОВОЕ

        ctk.CTkButton(self.sidebar, text="📝 Конвертер (TODO)", height=40,
                      fg_color="gray", hover_color="darkgray",
                      command=lambda: self.show_frame("stub2")).grid(row=3, column=0, padx=20, pady=8)

        ctk.CTkButton(self.sidebar, text="️ Задачи (TODO)", height=40,
                      fg_color="gray", hover_color="darkgray",
                      command=lambda: self.show_frame("stub3")).grid(row=4, column=0, padx=20, pady=8)

        # Основная область
        self.main_area = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_area.grid(row=0, column=1, sticky="nsew")

        self.frames = {}
        self.show_frame("currency")

    def show_frame(self, frame_name):
        for frame in self.frames.values():
            frame.grid_remove()

        if frame_name not in self.frames:
            if frame_name == "currency":
                self.frames[frame_name] = CurrencyTrackerFrame(self.main_area)
            elif frame_name == "budget":  # ← НОВОЕ
                self.frames[frame_name] = BudgetManagerFrame(self.main_area)
            elif frame_name == "stub2":
                self.frames[frame_name] = StubUtility2Frame(self.main_area)
            elif frame_name == "stub3":
                self.frames[frame_name] = StubUtility3Frame(self.main_area)

        self.frames[frame_name].grid(row=0, column=0, sticky="nsew", padx=20, pady=20)