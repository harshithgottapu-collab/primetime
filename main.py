import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
import random
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


BG_MAIN = "#111217"
BG_PANEL = "#181a20"
CARD = "#20232b"
ACCENT = "#4f8cff"
ACCENT2 = "#ff6bcb"
TEXT_MAIN = "#f5f5f7"
TEXT_MUTED = "#9b9ca1"

USERS_FILE = "users.json"

USER_DATA_TEMPLATE = {
    "notes": {
        "Math": [],
        "Science": [],
        "History": [],
        "English": [],
        "Art": [],
        "Computer Science": []
    },
    "schedule": [],
    "grades": [],
    "analytics": {
        "tests_taken": 0,
        "questions_right": 0,
        "questions_wrong": 0
    }
}

current_user = None
data = None


QUIZ_BANK = {
    "Math": {
        "Addition": [
            {"q": "7 + 5 = ?", "a": "12"},
            {"q": "12 + 9 = ?", "a": "21"},
            {"q": "25 + 17 = ?", "a": "42"},
            {"q": "100 + 250 = ?", "a": "350"},
            {"q": "48 + 51 = ?", "a": "99"},
        ],
        "Subtraction": [
            {"q": "15 - 7 = ?", "a": "8"},
            {"q": "30 - 12 = ?", "a": "18"},
            {"q": "50 - 25 = ?", "a": "25"},
            {"q": "100 - 45 = ?", "a": "55"},
            {"q": "90 - 33 = ?", "a": "57"},
        ],
        "Multiplication": [
            {"q": "7 × 6 = ?", "a": "42"},
            {"q": "8 × 9 = ?", "a": "72"},
            {"q": "5 × 12 = ?", "a": "60"},
            {"q": "11 × 11 = ?", "a": "121"},
            {"q": "9 × 4 = ?", "a": "36"},
        ],
        "Division": [
            {"q": "56 ÷ 7 = ?", "a": "8"},
            {"q": "81 ÷ 9 = ?", "a": "9"},
            {"q": "100 ÷ 4 = ?", "a": "25"},
            {"q": "72 ÷ 8 = ?", "a": "9"},
            {"q": "45 ÷ 5 = ?", "a": "9"},
        ],
        "Algebra Basics": [
            {"q": "Solve: x + 5 = 12. x = ?", "a": "7"},
            {"q": "Solve: 2x = 10. x = ?", "a": "5"},
            {"q": "Solve: 3x - 6 = 9. x = ?", "a": "5"},
            {"q": "Solve: x/4 = 3. x = ?", "a": "12"},
            {"q": "Solve: x - 7 = 0. x = ?", "a": "7"},
        ],
    },
    "Science": {
        "Cells": [
            {"q": "What is the basic unit of life?", "a": "cell"},
            {"q": "What part of the cell contains DNA?", "a": "nucleus"},
            {"q": "What structure produces energy in cells?", "a": "mitochondria"},
            {"q": "Plant cells have a rigid outer layer called the ____.", "a": "cell wall"},
            {"q": "What green pigment helps plants photosynthesize?", "a": "chlorophyll"},
        ],
        "Energy": [
            {"q": "Energy of motion is called ____ energy.", "a": "kinetic"},
            {"q": "Stored energy is called ____ energy.", "a": "potential"},
            {"q": "The SI unit of energy is the ____.", "a": "joule"},
            {"q": "Energy cannot be created or destroyed. This is the law of ____.", "a": "conservation"},
            {"q": "Food energy is measured in ____.", "a": "calories"},
        ],
        "Forces": [
            {"q": "The force that pulls objects toward Earth is ____.", "a": "gravity"},
            {"q": "Force is measured in ____.", "a": "newtons"},
            {"q": "F = m × a is whose second law?", "a": "newton"},
            {"q": "Friction always acts in the ____ direction of motion.", "a": "opposite"},
            {"q": "A push or pull on an object is called a ____.", "a": "force"},
        ],
        "Space": [
            {"q": "Our galaxy is called the ____.", "a": "milky way"},
            {"q": "The star at the center of our solar system is the ____.", "a": "sun"},
            {"q": "Earth is the ____ planet from the sun.", "a": "third"},
            {"q": "The path a planet takes around the sun is called its ____.","a": "orbit"},
            {"q": "A huge ball of gas that gives off light is a ____.", "a": "star"},
        ],
        "Chemistry Basics": [
            {"q": "The smallest unit of an element is an ____.", "a": "atom"},
            {"q": "H2O is the chemical formula for ____.", "a": "water"},
            {"q": "NaCl is commonly known as table ____.", "a": "salt"},
            {"q": "The center of an atom is called the ____.", "a": "nucleus"},
            {"q": "Substances made of only one type of atom are called ____.","a": "elements"},
        ],
    },
    "History": {
        "Mesozoic Era": [
            {"q": "The Mesozoic Era is known as the Age of ____.", "a": "reptiles"},
            {"q": "Which period came first: Triassic, Jurassic, or Cretaceous?", "a": "triassic"},
            {"q": "Dinosaurs went extinct at the end of which period?", "a": "cretaceous"},
            {"q": "The Mesozoic Era came after the ____ Era.", "a": "paleozoic"},
            {"q": "The Mesozoic Era lasted about ____ million years (approx).", "a": "180"},
        ],
        "Ancient Egypt": [
            {"q": "The river that supported Ancient Egypt was the ____.", "a": "nile"},
            {"q": "Egyptian rulers were called ____.", "a": "pharaohs"},
            {"q": "Huge tombs with triangular sides are called ____.", "a": "pyramids"},
            {"q": "Egyptian writing system is called ____.", "a": "hieroglyphics"},
            {"q": "The famous boy king was King ____.", "a": "tut"},
        ],
        "World War II": [
            {"q": "World War II began in ____ (year).", "a": "1939"},
            {"q": "World War II ended in ____ (year).", "a": "1945"},
            {"q": "The two main alliances were Allies and ____.","a": "axis"},
            {"q": "The attack on Pearl Harbor happened in ____ (year).", "a": "1941"},
            {"q": "The atomic bombs were dropped on Hiroshima and ____.", "a": "nagasaki"},
        ],
        "American Revolution": [
            {"q": "The American Revolution began in ____ (year).", "a": "1775"},
            {"q": "The Declaration of Independence was signed in ____.", "a": "1776"},
            {"q": "The war ended with the Treaty of ____.", "a": "paris"},
            {"q": "The first president of the U.S. was ____.", "a": "george washington"},
            {"q": "The famous midnight rider was Paul ____.", "a": "revere"},
        ],
        "Middle Ages": [
            {"q": "The Middle Ages are also called the ____ Ages.", "a": "dark"},
            {"q": "A system of lords, vassals, and serfs is called ____.","a": "feudalism"},
            {"q": "Armed warriors on horseback were called ____.", "a": "knights"},
            {"q": "The deadly disease that killed millions was the Black ____.", "a": "plague"},
            {"q": "Large churches built in this time are called ____ cathedrals.", "a": "gothic"},
        ],
    },
    "English": {
        "Grammar": [
            {"q": "A word that names a person, place, or thing is a ____.", "a": "noun"},
            {"q": "A word that shows action is a ____.", "a": "verb"},
            {"q": "A word that describes a noun is an ____.", "a": "adjective"},
            {"q": "A word that describes a verb is an ____.", "a": "adverb"},
            {"q": "He, she, and they are types of ____.","a": "pronouns"},
        ],
        "Vocabulary": [
            {"q": "Synonym of 'happy' is ____.", "a": "joyful"},
            {"q": "Antonym of 'hot' is ____.", "a": "cold"},
            {"q": "A word with the opposite meaning is called an ____.", "a": "antonym"},
            {"q": "A word with a similar meaning is called a ____.", "a": "synonym"},
            {"q": "The dictionary tells you the ____ of a word.", "a": "definition"},
        ],
        "Reading Comprehension": [
            {"q": "The main idea is the ____ point of a passage.", "a": "central"},
            {"q": "Details that support the main idea are called ____ details.", "a": "supporting"},
            {"q": "A guess based on clues and knowledge is an ____.", "a": "inference"},
            {"q": "The time and place of a story is its ____.", "a": "setting"},
            {"q": "The events of a story make up the ____.", "a": "plot"},
        ],
        "Literary Devices": [
            {"q": "Comparing two things using 'like' or 'as' is a ____.", "a": "simile"},
            {"q": "Comparing two things without 'like' or 'as' is a ____.", "a": "metaphor"},
            {"q": "Giving human traits to non-human things is ____.", "a": "personification"},
            {"q": "An extreme exaggeration is called ____.", "a": "hyperbole"},
            {"q": "Words that imitate sounds are called ____.", "a": "onomatopoeia"},
        ],
        "Writing Skills": [
            {"q": "The first sentence of a paragraph is the ____ sentence.", "a": "topic"},
            {"q": "Sentences in a paragraph should be ____ to the topic.", "a": "related"},
            {"q": "A piece of writing with an introduction, body, and conclusion is an ____.", "a": "essay"},
            {"q": "Checking writing for mistakes is called ____.", "a": "editing"},
            {"q": "The last paragraph of an essay is the ____.", "a": "conclusion"},
        ],
    },
    "Art": {
        "Color Theory": [
            {"q": "Red, blue, and yellow are ____ colors.", "a": "primary"},
            {"q": "Mixing blue and yellow makes ____.", "a": "green"},
            {"q": "Black, white, and gray are ____ colors.", "a": "neutral"},
            {"q": "Colors opposite on the color wheel are ____ colors.", "a": "complementary"},
            {"q": "Lightness or darkness of a color is called ____.", "a": "value"},
        ],
        "Art History": [
            {"q": "Leonardo da Vinci painted the ____ Lisa.", "a": "mona"},
            {"q": "Vincent van Gogh painted Starry ____.", "a": "night"},
            {"q": "Pablo Picasso helped create ____ art.", "a": "cubist"},
            {"q": "The Renaissance began in which country?", "a": "italy"},
            {"q": "Michelangelo painted the Sistine ____.", "a": "chapel"},
        ],
        "Drawing Basics": [
            {"q": "Light sketch lines are called ____ lines.", "a": "construction"},
            {"q": "Darkest areas in shading are called ____.", "a": "shadows"},
            {"q": "Lightest areas in shading are called ____.", "a": "highlights"},
            {"q": "Drawing what you see is called drawing from ____.", "a": "observation"},
            {"q": "Lines that show edges are called ____ lines.", "a": "contour"},
        ],
        "Famous Artists": [
            {"q": "Who painted the Mona Lisa?", "a": "leonardo da vinci"},
            {"q": "Who cut off part of his own ear?", "a": "vincent van gogh"},
            {"q": "Who is known for Campbell's Soup Cans?", "a": "andy warhol"},
            {"q": "Who painted The Persistence of Memory?", "a": "salvador dali"},
            {"q": "Who is known for water lilies paintings?", "a": "claude monet"},
        ],
        "Techniques Quiz": [
            {"q": "Blending colors smoothly is called ____.", "a": "blending"},
            {"q": "Using dots to create shading is called ____.", "a": "stippling"},
            {"q": "Using lines to create shading is called ____.", "a": "hatching"},
            {"q": "Scratching into paint to reveal layers is called ____.", "a": "sgraffito"},
            {"q": "Painting on wet plaster is called ____.", "a": "fresco"},
        ],
    },
    "Computer Science": {
        "Binary Quiz": [
            {"q": "Binary uses digits 0 and ____.", "a": "1"},
            {"q": "Binary is base ____.", "a": "2"},
            {"q": "In binary, 10 represents decimal ____.", "a": "2"},
            {"q": "In binary, 101 represents decimal ____.", "a": "5"},
            {"q": "In binary, 1000 represents decimal ____.", "a": "8"},
        ],
        "Algorithms Quiz": [
            {"q": "A step-by-step process to solve a problem is an ____.", "a": "algorithm"},
            {"q": "Sorting a list from smallest to largest is called ____ sort.", "a": "ascending"},
            {"q": "Searching by repeatedly halving a list is ____ search.", "a": "binary"},
            {"q": "Flowcharts often use arrows to show ____.", "a": "flow"},
            {"q": "A mistake in code is called a ____.", "a": "bug"},
        ],
        "Hardware Quiz": [
            {"q": "The brain of the computer is the ____.", "a": "cpu"},
            {"q": "Long-term storage device is called a ____ drive.", "a": "hard"},
            {"q": "Temporary memory used while running programs is ____.", "a": "ram"},
            {"q": "A physical part of the computer is called ____.", "a": "hardware"},
            {"q": "A device used to move the cursor is a ____.","a": "mouse"},
        ],
        "Software Quiz": [
            {"q": "Programs that run on a computer are called ____.", "a": "software"},
            {"q": "Windows and macOS are types of ____ systems.", "a": "operating"},
            {"q": "Apps on your phone are examples of ____ software.", "a": "application"},
            {"q": "Instructions written for a computer are called ____.", "a": "code"},
            {"q": "A collection of related programs is called a ____.", "a": "suite"},
        ],
        "Internet Basics": [
            {"q": "WWW stands for World Wide ____.", "a": "web"},
            {"q": "A website address is called a ____.", "a": "url"},
            {"q": "Sending unwanted emails is called ____.", "a": "spam"},
            {"q": "A global network of computers is the ____.", "a": "internet"},
            {"q": "A program used to view websites is a web ____.", "a": "browser"},
        ],
    },
}

def random_addition():
    a = random.randint(1, 50)
    b = random.randint(1, 50)
    return f"{a} + {b} = ?", str(a + b)

def random_subtraction():
    a = random.randint(20, 100)
    b = random.randint(1, 19)
    return f"{a} - {b} = ?", str(a - b)

def random_multiplication():
    a = random.randint(2, 12)
    b = random.randint(2, 12)
    return f"{a} × {b} = ?", str(a * b)

def random_division():
    b = random.randint(2, 12)
    res = random.randint(2, 12)
    a = b * res
    return f"{a} ÷ {b} = ?", str(res)

def random_algebra():
    x = random.randint(1, 20)
    return f"Solve: x + {x} = {2 * x}. x = ?", str(x)

RANDOM_GENERATORS = {
    ("Math", "Addition"): random_addition,
    ("Math", "Subtraction"): random_subtraction,
    ("Math", "Multiplication"): random_multiplication,
    ("Math", "Division"): random_division,
    ("Math", "Algebra Basics"): random_algebra,
}


def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    try:
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

def get_user_data_file(username):
    safe_name = username.replace(" ", "_")
    return f"users_{safe_name}_data.json"

def load_user_data(username):
    global data
    path = get_user_data_file(username)
    if not os.path.exists(path):
        data = json.loads(json.dumps(USER_DATA_TEMPLATE))
        save_user_data(username)
    else:
        try:
            with open(path, "r") as f:
                loaded = json.load(f)
        except:
            loaded = json.loads(json.dumps(USER_DATA_TEMPLATE))
        for k, v in USER_DATA_TEMPLATE.items():
            if k not in loaded:
                loaded[k] = v
        data = loaded

def save_user_data(username):
    if username is None or data is None:
        return
    path = get_user_data_file(username)
    with open(path, "w") as f:
        json.dump(data, f, indent=4)


class RequiresLoginMixin:
    def _ensure_logged_in(self):
        if data is None:
            messagebox.showwarning("Error", "You must log in first.")
            return False
        return True


def attach_placeholder(entry: ttk.Entry, text: str):
    def on_focus_in(e):
        if entry.get() == text:
            entry.delete(0, tk.END)
    def on_focus_out(e):
        if not entry.get():
            entry.insert(0, text)
    entry.insert(0, text)
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)

class ScrollableFrame(ttk.Frame):
    def __init__(self, parent, style_name="TFrame", **kwargs):
        super().__init__(parent, style=style_name, **kwargs)
        self.canvas = tk.Canvas(self, bg=BG_PANEL, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = ttk.Frame(self.canvas, style=style_name)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.canvas.bind("<MouseWheel>", self._on_mousewheel)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


class StudentApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Prime Time Studies")
        self.geometry("1000x650")
        self.configure(bg=BG_MAIN)

        self.bg_canvas = tk.Canvas(self, highlightthickness=0, bd=0)
        self.bg_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)
        self.after(50, self._draw_gradient)

        self.style = ttk.Style(self)
        self._setup_style()

        self.sidebar = None
        self.sidebar_open = False

        self.topbar = ttk.Frame(self, style="Topbar.TFrame")
        self.topbar.pack(side="top", fill="x")

        self.menu_button = ttk.Button(
            self.topbar, text="☰", style="TopbarButton.TButton",
            command=self.toggle_sidebar, width=3
        )
        self.menu_button.pack(side="left", padx=10, pady=8)

        self.title_label = ttk.Label(
            self.topbar, text="Prime Time Studies",
            style="TopbarTitle.TLabel"
        )
        self.title_label.pack(side="left", padx=10)

        self.user_label = ttk.Label(
            self.topbar, text="Not logged in",
            style="TopbarUser.TLabel"
        )
        self.user_label.pack(side="right", padx=10)

        self.content = ttk.Frame(self, style="TFrame")
        self.content.pack(side="top", fill="both", expand=True)

        self.frames = {}
        self.current_frame = None

        self.quiz_subject = None
        self.quiz_category = None
        self.quiz_questions = []
        self.quiz_index = 0
        self.quiz_correct = 0

        for F in (
            LoginScreen, RegisterScreen, HomeScreen,
            NotesScreen, ScheduleScreen,
            QuizSubjectScreen, QuizCategoryScreen, QuizModeScreen,
            QuizQuestionScreen, QuizResultScreen,
            AnalyticsScreen, HowToUseScreen,
            FlashcardScreen, GradesScreen, TasksScreen
        ):
            frame = F(self.content, self)
            self.frames[F] = frame

        self.show_frame(LoginScreen, animate=False)
        self.bind("<Configure>", self._on_resize)

    def _on_resize(self, event):
        self._draw_gradient()

    def _draw_gradient(self):
        self.bg_canvas.delete("all")
        w = self.winfo_width() or 1000
        h = self.winfo_height() or 650
        steps = 80
        for i in range(steps):
            c = int(17 + (24 - 17) * (i / steps))
            color = f"#{c:02x}{c:02x}{(c+3):02x}"
            self.bg_canvas.create_rectangle(
                0, h * i / steps, w, h * (i + 1) / steps,
                outline="", fill=color
            )

    def _setup_style(self):
        self.style.theme_use("clam")

        self.style.configure("TFrame", background=BG_MAIN)
        self.style.configure("Panel.TFrame", background=BG_PANEL, borderwidth=1, relief="flat")
        self.style.configure("Card.TFrame", background=CARD, borderwidth=1, relief="flat")
        self.style.configure("CardHover.TFrame", background="#262a33", borderwidth=1, relief="flat")

        self.style.configure("TLabel", background=BG_MAIN, foreground=TEXT_MAIN, font=("Segoe UI", 11))
        self.style.configure("Muted.TLabel", background=BG_MAIN, foreground=TEXT_MUTED, font=("Segoe UI", 10))

        self.style.configure(
            "TButton",
            background=ACCENT,
            foreground=BG_MAIN,
            font=("Segoe UI", 10, "bold"),
            padding=(12, 7),
            borderwidth=0,
            relief="flat"
        )
        self.style.map("TButton", background=[("active", "#6f9cff")])

        self.style.configure(
            "Accent.TButton",
            background=ACCENT2,
            foreground=BG_MAIN,
            font=("Segoe UI", 10, "bold"),
            padding=(12, 7),
            borderwidth=0,
            relief="flat"
        )
        self.style.map("Accent.TButton", background=[("active", "#ff85d5")])

        self.style.configure(
            "Danger.TButton",
            background="#e53e3e",
            foreground="#ffffff",
            font=("Segoe UI", 9, "bold"),
            padding=(8, 5),
            borderwidth=0,
            relief="flat"
        )
        self.style.map("Danger.TButton", background=[("active", "#fc5a5a")])

        self.style.configure("Topbar.TFrame", background="#15161c")
        self.style.configure("TopbarTitle.TLabel", background="#15161c", foreground=TEXT_MAIN, font=("Segoe UI", 12, "bold"))
        self.style.configure("TopbarUser.TLabel", background="#15161c", foreground=TEXT_MUTED, font=("Segoe UI", 10))
        self.style.configure("TopbarButton.TButton", background="#15161c", foreground=TEXT_MAIN, font=("Segoe UI", 12, "bold"), padding=2, borderwidth=0)
        self.style.map("TopbarButton.TButton", background=[("active", "#20222a")])

        self.style.configure("TEntry", fieldbackground=CARD, foreground=TEXT_MAIN, bordercolor="#2b2f3a", padding=6)
        self.style.configure("TMenubutton", background=CARD, foreground=TEXT_MAIN, padding=4)

    def toggle_sidebar(self):
        if self.sidebar_open:
            self.hide_sidebar()
        else:
            self.show_sidebar()

    def show_sidebar(self):
        if self.sidebar is not None:
            return
        self.sidebar_open = True
        self.sidebar = ttk.Frame(self, style="Panel.TFrame")
        width = 220
        self.sidebar.place(x=-width, y=self.topbar.winfo_height(), width=width,
                           height=self.winfo_height() - self.topbar.winfo_height())

        items = [
            ("Home", HomeScreen),
            ("Notes", NotesScreen),
            ("Schedule & Planner", ScheduleScreen),
            ("Smart Quiz", QuizSubjectScreen),
            ("Flashcards", FlashcardScreen),
            ("Grades", GradesScreen),
            ("Tasks", TasksScreen),
            ("Analytics", AnalyticsScreen),
            ("How to Use", HowToUseScreen),
            ("Logout", "logout"),
        ]

        for text, target in items:
            btn = ttk.Button(self.sidebar, text=text, style="TButton",
                             command=(lambda t=target: self._sidebar_action(t)))
            btn.pack(fill="x", padx=10, pady=4)

        self._animate_sidebar_in(-width, 0)

    def _animate_sidebar_in(self, x, target):
        if x >= target:
            self.sidebar.place(x=target, y=self.topbar.winfo_height())
            return
        self.sidebar.place(x=x, y=self.topbar.winfo_height())
        self.after(10, lambda: self._animate_sidebar_in(x + 20, target))

    def hide_sidebar(self):
        if self.sidebar is None:
            return
        self._animate_sidebar_out(self.sidebar.winfo_x(), -self.sidebar.winfo_width())

    def _animate_sidebar_out(self, x, target):
        if x <= target:
            self.sidebar.destroy()
            self.sidebar = None
            self.sidebar_open = False
            return
        self.sidebar.place(x=x, y=self.topbar.winfo_height())
        self.after(10, lambda: self._animate_sidebar_out(x - 20, target))

    def _sidebar_action(self, target):
        if target == "logout":
            self.logout()
        else:
            self.show_frame(target)
        self.hide_sidebar()

    def logout(self):
        global current_user, data
        if current_user is not None:
            save_user_data(current_user)
        current_user = None
        data = None
        self.user_label.config(text="Not logged in")
        self.show_frame(LoginScreen)

    def show_frame(self, screen, animate=True, **kwargs):
        frame = self.frames[screen]
        if hasattr(frame, "on_show"):
            frame.on_show(**kwargs)
        if self.current_frame is not None:
            self.current_frame.place_forget()
        frame.place(relwidth=1, relheight=1)
        self.current_frame = frame
        if animate:
            self._fade_in(frame)

    def _fade_in(self, frame, step=0):
        shades = ["#101117", "#111217", "#121319", "#13141b", BG_MAIN]
        if step >= len(shades):
            return
        frame.configure(style="TFrame")
        self.style.configure("TFrame", background=shades[step])
        self.after(25, lambda: self._fade_in(frame, step + 1))

    def pulse_frame(self, frame, steps=4):
        def step_fn(i):
            if i >= steps:
                frame.configure(style="Card.TFrame")
                return
            style_name = "CardHover.TFrame" if i % 2 == 0 else "Card.TFrame"
            frame.configure(style=style_name)
            self.after(90, lambda: step_fn(i + 1))
        step_fn(0)


class LoginScreen(ttk.Frame):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        container = ttk.Frame(self, style="Card.TFrame")
        container.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.4)

        title = ttk.Label(container, text="Prime Time Studies", font=("Segoe UI", 22, "bold"))
        title.grid(row=0, column=0, columnspan=2, pady=(20, 5), padx=30, sticky="w")

        subtitle = ttk.Label(container, text="Log in to your study hub", style="Muted.TLabel")
        subtitle.grid(row=1, column=0, columnspan=2, pady=(0, 20), padx=30, sticky="w")

        self.username_entry = ttk.Entry(container, width=30)
        self.username_entry.grid(row=2, column=0, columnspan=2, pady=5, padx=30, sticky="ew")
        attach_placeholder(self.username_entry, "Username")

        self.password_entry = ttk.Entry(container, width=30, show="*")
        self.password_entry.grid(row=3, column=0, columnspan=2, pady=5, padx=30, sticky="ew")
        attach_placeholder(self.password_entry, "password")

        login_btn = ttk.Button(container, text="Login", command=self.login, style="TButton")
        login_btn.grid(row=4, column=0, columnspan=2, pady=(20, 5), padx=30, sticky="ew")

        register_btn = ttk.Button(container, text="Create Account",
                                  command=lambda: app.show_frame(RegisterScreen), style="Accent.TButton")
        register_btn.grid(row=5, column=0, columnspan=2, pady=(0, 20), padx=30, sticky="ew")

        container.columnconfigure(0, weight=1)
        container.columnconfigure(1, weight=1)

    def login(self):
        global current_user, data
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password or username == "Username" or password == "password":
            messagebox.showwarning("Error", "Username and password required.")
            return

        if len(username) < 8:
            messagebox.showwarning("Error", "Username must be at least 8 characters.")
            return
        if len(password) < 8:
            messagebox.showwarning("Error", "Password must be at least 8 characters.")
            return

        users = load_users()
        if username not in users or users[username]["password"] != password:
            messagebox.showwarning("Error", "Invalid username or password.")
            return

        current_user = username
        load_user_data(username)
        self.app.user_label.config(text=f"Logged in as {username}")
        messagebox.showinfo("Welcome", f"Logged in as {username}")
        self.app.show_frame(HomeScreen)

class RegisterScreen(ttk.Frame):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        container = ttk.Frame(self, style="Card.TFrame")
        container.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.4)

        title = ttk.Label(container, text="Create Account", font=("Segoe UI", 22, "bold"))
        title.grid(row=0, column=0, columnspan=2, pady=(20, 5), padx=30, sticky="w")

        subtitle = ttk.Label(container, text="Set up your organizer profile", style="Muted.TLabel")
        subtitle.grid(row=1, column=0, columnspan=2, pady=(0, 5), padx=30, sticky="w")

        hint = ttk.Label(container, text="Username and password must be at least 8 characters", style="Muted.TLabel")
        hint.grid(row=2, column=0, columnspan=2, pady=(0, 15), padx=30, sticky="w")

        self.username_entry = ttk.Entry(container, width=30)
        self.username_entry.grid(row=3, column=0, columnspan=2, pady=5, padx=30, sticky="ew")
        attach_placeholder(self.username_entry, "Username (min 8 chars)")

        self.password_entry = ttk.Entry(container, width=30, show="*")
        self.password_entry.grid(row=4, column=0, columnspan=2, pady=5, padx=30, sticky="ew")
        attach_placeholder(self.password_entry, "Password (min 8 chars)")

        create_btn = ttk.Button(container, text="Create Account", command=self.register, style="TButton")
        create_btn.grid(row=5, column=0, columnspan=2, pady=(20, 5), padx=30, sticky="ew")

        back_btn = ttk.Button(container, text="Back to Login",
                              command=lambda: app.show_frame(LoginScreen), style="Accent.TButton")
        back_btn.grid(row=6, column=0, columnspan=2, pady=(0, 20), padx=30, sticky="ew")

        container.columnconfigure(0, weight=1)
        container.columnconfigure(1, weight=1)

    def register(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        placeholders = ["Username (min 8 chars)", "Password (min 8 chars)"]
        if not username or not password or username in placeholders or password in placeholders:
            messagebox.showwarning("Error", "Username and password required.")
            return

        if len(username) < 8:
            messagebox.showwarning("Error", "Username must be at least 8 characters.")
            return
        if len(password) < 8:
            messagebox.showwarning("Error", "Password must be at least 8 characters.")
            return

        users = load_users()
        if username in users:
            messagebox.showwarning("Error", "Username already exists.")
            return

        users[username] = {"password": password}
        save_users(users)
        load_user_data(username)
        save_user_data(username)
        messagebox.showinfo("Success", "Account created. You can now log in.")
        self.app.show_frame(LoginScreen)

class HomeScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=(24, 10), padx=30)

        title = ttk.Label(header, text="Dashboard", font=("Segoe UI", 22, "bold"))
        subtitle = ttk.Label(header, text="Your study control center", style="Muted.TLabel")
        title.pack(anchor="w")
        subtitle.pack(anchor="w")

        grid_shell = ttk.Frame(self, style="Panel.TFrame")
        grid_shell.pack(pady=10, padx=30, fill="both", expand=True)

        grid = ttk.Frame(grid_shell, style="Panel.TFrame")
        grid.pack(padx=16, pady=16, fill="both", expand=True)

        cards = [
            ("Notes", "Turn class content into quick Q&A cards", NotesScreen),
            ("Schedule & Planner", "Plan your week and study blocks", ScheduleScreen),
            ("Smart Quiz", "Practice by subject and topic", QuizSubjectScreen),
            ("Flashcards", "Review key facts quickly", FlashcardScreen),
            ("Grades", "Input and track your grades", GradesScreen),
            ("Tasks", "View and manage your tasks", TasksScreen),
            ("Analytics", "See how your study pays off", AnalyticsScreen),
            ("How to Use", "Quick guide to this app", HowToUseScreen),
        ]

        for i, (title_text, desc, screen) in enumerate(cards):
            card = ttk.Frame(grid, style="Card.TFrame")
            card.grid(row=i // 3, column=i % 3, padx=15, pady=15, sticky="nsew")
            self.make_hoverable_card(card)

            lbl = ttk.Label(card, text=title_text, font=("Segoe UI", 11, "bold"))
            sub = ttk.Label(card, text=desc, style="Muted.TLabel", wraplength=180)
            btn = ttk.Button(card, text="Open", command=lambda s=screen: app.show_frame(s))

            lbl.pack(anchor="w", pady=(10, 2), padx=10)
            sub.pack(anchor="w", pady=(0, 8), padx=10)
            btn.pack(pady=(0, 10), padx=10, fill="x")

        for i in range(3):
            grid.columnconfigure(i, weight=1)
        for i in range(3):
            grid.rowconfigure(i, weight=1)

    def make_hoverable_card(self, card: ttk.Frame):
        def on_enter(e): card.configure(style="CardHover.TFrame")
        def on_leave(e): card.configure(style="Card.TFrame")
        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)

class NotesScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app
        self._selected_index = None

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        title = ttk.Label(header, text="Notes (Q & A)", font=("Segoe UI", 20, "bold"))
        subtitle = ttk.Label(header, text="Turn your lessons into question-answer cards", style="Muted.TLabel")
        title.pack(side="left")
        subtitle.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(HomeScreen))
        back_btn.pack(side="right")

        input_card = ttk.Frame(self, style="Panel.TFrame")
        input_card.pack(pady=10, padx=30, fill="x")

        top = ttk.Frame(input_card, style="Panel.TFrame")
        top.pack(pady=10, padx=10, fill="x")

        ttk.Label(top, text="Class:").pack(side="left", padx=(0, 10))
        self.class_var = tk.StringVar(value="Math")
        self.class_menu = ttk.OptionMenu(top, self.class_var, "Math",
                                          *USER_DATA_TEMPLATE["notes"].keys(),
                                          command=lambda _: self.refresh_notes())
        self.class_menu.pack(side="left")

        form = ttk.Frame(input_card, style="Panel.TFrame")
        form.pack(pady=10, padx=10, fill="x")

        ttk.Label(form, text="Question:").pack(anchor="w")
        self.q_entry = tk.Text(form, height=3, bg=CARD, fg=TEXT_MAIN,
                               insertbackground=TEXT_MAIN, bd=0, relief="flat")
        self.q_entry.pack(fill="x", pady=(5, 10))

        ttk.Label(form, text="Answer:").pack(anchor="w")
        self.a_entry = tk.Text(form, height=2, bg=CARD, fg=TEXT_MAIN,
                               insertbackground=TEXT_MAIN, bd=0, relief="flat")
        self.a_entry.pack(fill="x", pady=(5, 10))

        add_btn = ttk.Button(input_card, text="Add Q&A", style="TButton", command=self.add_note)
        add_btn.pack(pady=(0, 10), padx=10, anchor="w")
        list_label = ttk.Label(self, text="Your Notes", font=("Segoe UI", 12, "bold"))
        list_label.pack(anchor="w", padx=30, pady=(10, 4))

        self.scroll_container = ttk.Frame(self, style="Panel.TFrame")
        self.scroll_container.pack(fill="both", expand=True, padx=30, pady=(0, 10))

        self.notes_scroll = ScrollableFrame(self.scroll_container, style_name="Panel.TFrame")
        self.notes_scroll.pack(fill="both", expand=True)
        self.notes_inner = self.notes_scroll.scrollable_frame

    def on_show(self):
        self.refresh_notes()

    def add_note(self):
        if not self._ensure_logged_in():
            return
        subject = self.class_var.get()
        q = self.q_entry.get("1.0", tk.END).strip()
        a = self.a_entry.get("1.0", tk.END).strip()
        if q and a:
            data["notes"][subject].append({"question": q, "answer": a})
            save_user_data(current_user)
            self.q_entry.delete("1.0", tk.END)
            self.a_entry.delete("1.0", tk.END)
            self.refresh_notes()
        else:
            messagebox.showwarning("Error", "Both question and answer are required.")

    def refresh_notes(self):
        if not self._ensure_logged_in():
            return
        for widget in self.notes_inner.winfo_children():
            widget.destroy()

        subject = self.class_var.get()
        notes = data["notes"][subject]

        if not notes:
            ttk.Label(self.notes_inner, text="No notes yet. Add your first Q&A above!",
                      style="Muted.TLabel").pack(pady=10, padx=10)
            return

        for i, note in enumerate(notes):
            self._make_note_row(i, note, subject)

    def _make_note_row(self, index, note, subject):
        row = tk.Frame(self.notes_inner, bg=CARD, cursor="hand2")
        row.pack(fill="x", pady=3, padx=5)

        inner = tk.Frame(row, bg=CARD)
        inner.pack(fill="x", padx=10, pady=8)

        q_lbl = tk.Label(inner, text=f"Q: {note['question']}", bg=CARD, fg=TEXT_MAIN,
                         font=("Segoe UI", 10, "bold"), anchor="w", justify="left", wraplength=600)
        q_lbl.pack(anchor="w")

        a_lbl = tk.Label(inner, text=f"A: {note['answer']}", bg=CARD, fg=TEXT_MUTED,
                         font=("Segoe UI", 10), anchor="w", justify="left", wraplength=600)
        a_lbl.pack(anchor="w", pady=(2, 0))

        self.trash_btn = None

        def toggle_trash(e, r=row, idx=index, s=subject):
            for widget in self.notes_inner.winfo_children():
                for child in widget.winfo_children():
                    for grandchild in child.winfo_children():
                        if isinstance(grandchild, tk.Button) and grandchild.cget("text") == "🗑 Delete":
                            grandchild.destroy()

            trash = tk.Button(inner, text="🗑 Delete", bg="#e53e3e", fg="white",
                              font=("Segoe UI", 9, "bold"), bd=0, padx=8, pady=4,
                              cursor="hand2",
                              command=lambda: self.delete_note(idx, s))
            trash.pack(anchor="e", pady=(4, 0))

        row.bind("<Button-1>", toggle_trash)
        inner.bind("<Button-1>", toggle_trash)
        q_lbl.bind("<Button-1>", toggle_trash)
        a_lbl.bind("<Button-1>", toggle_trash)

    def delete_note(self, index, subject):
        if not self._ensure_logged_in():
            return
        if messagebox.askyesno("Delete Note", "Remove this note?"):
            data["notes"][subject].pop(index)
            save_user_data(current_user)
            self.refresh_notes()

class ScheduleScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        title = ttk.Label(header, text="Schedule & Study Planner", font=("Segoe UI", 20, "bold"))
        subtitle = ttk.Label(header, text="Manage events, clubs, and study blocks in one place",
                             style="Muted.TLabel")
        title.pack(side="left")
        subtitle.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(HomeScreen))
        back_btn.pack(side="right")


        tab_frame = ttk.Frame(self, style="TFrame")
        tab_frame.pack(fill="x", padx=30, pady=(0, 10))

        self.active_tab = tk.StringVar(value="events")

        self.events_tab_btn = tk.Button(tab_frame, text="Events & Clubs",
                                        bg=ACCENT, fg=BG_MAIN, font=("Segoe UI", 10, "bold"),
                                        bd=0, padx=16, pady=6, cursor="hand2",
                                        command=lambda: self.switch_tab("events"))
        self.events_tab_btn.pack(side="left", padx=(0, 5))

        self.study_tab_btn = tk.Button(tab_frame, text="Study Blocks",
                                       bg=CARD, fg=TEXT_MUTED, font=("Segoe UI", 10, "bold"),
                                       bd=0, padx=16, pady=6, cursor="hand2",
                                       command=lambda: self.switch_tab("study"))
        self.study_tab_btn.pack(side="left")

        self.main_area = ttk.Frame(self, style="TFrame")
        self.main_area.pack(fill="both", expand=True, padx=30)

        self.events_panel = self._build_events_panel(self.main_area)
        self.study_panel = self._build_study_panel(self.main_area)

        self.events_panel.pack(fill="both", expand=True)

    def switch_tab(self, tab):
        self.active_tab.set(tab)
        if tab == "events":
            self.events_tab_btn.config(bg=ACCENT, fg=BG_MAIN)
            self.study_tab_btn.config(bg=CARD, fg=TEXT_MUTED)
            self.study_panel.pack_forget()
            self.events_panel.pack(fill="both", expand=True)
            self.refresh_events()
        else:
            self.study_tab_btn.config(bg=ACCENT, fg=BG_MAIN)
            self.events_tab_btn.config(bg=CARD, fg=TEXT_MUTED)
            self.events_panel.pack_forget()
            self.study_panel.pack(fill="both", expand=True)
            self.refresh_study()

    def _build_events_panel(self, parent):
        panel = ttk.Frame(parent, style="TFrame")

        input_card = ttk.Frame(panel, style="Panel.TFrame")
        input_card.pack(fill="x", pady=(0, 10))

        self.event_entry = ttk.Entry(input_card, width=40)
        self.event_entry.pack(pady=5, padx=10, fill="x")
        attach_placeholder(self.event_entry, "Event/Club name")

        self.day_entry = ttk.Entry(input_card, width=40)
        self.day_entry.pack(pady=5, padx=10, fill="x")
        attach_placeholder(self.day_entry, "Day of the week")

        ttk.Button(input_card, text="Add Event", style="TButton",
                   command=self.add_event).pack(pady=(0, 10), padx=10, anchor="w")

        ttk.Label(panel, text="Your Events", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(4, 4))

        scroll = ScrollableFrame(panel, style_name="Panel.TFrame")
        scroll.pack(fill="both", expand=True)
        self.events_inner = scroll.scrollable_frame

        return panel

    def _build_study_panel(self, parent):
        panel = ttk.Frame(parent, style="TFrame")

        input_card = ttk.Frame(panel, style="Panel.TFrame")
        input_card.pack(fill="x", pady=(0, 10))

        self.study_subject_var = tk.StringVar(value="Math")
        row = ttk.Frame(input_card, style="Panel.TFrame")
        row.pack(fill="x", padx=10, pady=5)
        ttk.Label(row, text="Subject:").pack(side="left", padx=(0, 8))
        ttk.OptionMenu(row, self.study_subject_var, "Math",
                       *USER_DATA_TEMPLATE["notes"].keys()).pack(side="left")

        self.time_entry = ttk.Entry(input_card, width=40)
        self.time_entry.pack(pady=5, padx=10, fill="x")
        attach_placeholder(self.time_entry, "Time (e.g., 4:00-4:30 PM)")

        self.goal_entry = ttk.Entry(input_card, width=40)
        self.goal_entry.pack(pady=5, padx=10, fill="x")
        attach_placeholder(self.goal_entry, "Goal (e.g., review chapter 3)")

        ttk.Button(input_card, text="Add Study Block", style="TButton",
                   command=self.add_study_block).pack(pady=(0, 10), padx=10, anchor="w")

        ttk.Label(panel, text="Your Study Blocks", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(4, 4))

        scroll = ScrollableFrame(panel, style_name="Panel.TFrame")
        scroll.pack(fill="both", expand=True)
        self.study_inner = scroll.scrollable_frame

        return panel

    def on_show(self):
        self.refresh_events()

    def add_event(self):
        if not self._ensure_logged_in():
            return
        event = self.event_entry.get().strip()
        day = self.day_entry.get().strip()
        if event and day and event != "Event/Club name" and day != "Day of the week":
            data["schedule"].append({"event": event, "day": day, "type": "event"})
            save_user_data(current_user)
            self.refresh_events()
        else:
            messagebox.showwarning("Error", "Both fields required.")

    def add_study_block(self):
        if not self._ensure_logged_in():
            return
        subject = self.study_subject_var.get()
        time_str = self.time_entry.get().strip()
        goal = self.goal_entry.get().strip()
        if (time_str and goal and
                time_str != "Time (e.g., 4:00-4:30 PM)" and
                goal != "Goal (e.g., review chapter 3)"):
            data["schedule"].append({
                "subject": subject, "time": time_str,
                "goal": goal, "type": "study",
                "done": False
            })
            save_user_data(current_user)
            self.refresh_study()
        else:
            messagebox.showwarning("Error", "All fields required.")

    def refresh_events(self):
        if not self._ensure_logged_in():
            return
        for widget in self.events_inner.winfo_children():
            widget.destroy()

        events = [item for item in data["schedule"] if item.get("type") == "event"]
        if not events:
            tk.Label(self.events_inner, text="No events yet. Add one above!",
                     bg=BG_PANEL, fg=TEXT_MUTED, font=("Segoe UI", 10)).pack(pady=10, padx=10)
            return

        for i, item in enumerate(events):
            real_idx = next(j for j, s in enumerate(data["schedule"]) if s is item)
            self._make_event_row(real_idx, item)

    def _make_event_row(self, index, item):
        row = tk.Frame(self.events_inner, bg=CARD, cursor="hand2")
        row.pack(fill="x", pady=3, padx=5)

        inner = tk.Frame(row, bg=CARD)
        inner.pack(fill="x", padx=10, pady=8)

        lbl = tk.Label(inner, text=f"{item['day']}  —  {item['event']}",
                       bg=CARD, fg=TEXT_MAIN, font=("Segoe UI", 10), anchor="w")
        lbl.pack(anchor="w")

        def show_trash(e, idx=index, inn=inner):
            for w in inn.winfo_children():
                if isinstance(w, tk.Button):
                    w.destroy()
            tk.Button(inn, text="🗑 Delete", bg="#e53e3e", fg="white",
                      font=("Segoe UI", 9, "bold"), bd=0, padx=8, pady=4,
                      cursor="hand2",
                      command=lambda: self.delete_schedule_item(idx)).pack(anchor="e", pady=(4, 0))

        row.bind("<Button-1>", show_trash)
        inner.bind("<Button-1>", show_trash)
        lbl.bind("<Button-1>", show_trash)

    def refresh_study(self):
        if not self._ensure_logged_in():
            return
        for widget in self.study_inner.winfo_children():
            widget.destroy()

        study_items = [item for item in data["schedule"] if item.get("type") == "study"]
        if not study_items:
            tk.Label(self.study_inner, text="No study blocks yet. Add one above!",
                     bg=BG_PANEL, fg=TEXT_MUTED, font=("Segoe UI", 10)).pack(pady=10, padx=10)
            return

        for item in study_items:
            real_idx = next(j for j, s in enumerate(data["schedule"]) if s is item)
            self._make_study_row(real_idx, item)

    def _make_study_row(self, index, item):
        row = tk.Frame(self.study_inner, bg=CARD, cursor="hand2")
        row.pack(fill="x", pady=3, padx=5)

        inner = tk.Frame(row, bg=CARD)
        inner.pack(fill="x", padx=10, pady=8)

        lbl = tk.Label(inner, text=f"{item['time']}  —  {item['subject']}: {item['goal']}",
                       bg=CARD, fg=TEXT_MAIN, font=("Segoe UI", 10), anchor="w", wraplength=650)
        lbl.pack(anchor="w")

        def show_trash(e, idx=index, inn=inner):
            for w in inn.winfo_children():
                if isinstance(w, tk.Button):
                    w.destroy()
            tk.Button(inn, text="🗑 Delete", bg="#e53e3e", fg="white",
                      font=("Segoe UI", 9, "bold"), bd=0, padx=8, pady=4,
                      cursor="hand2",
                      command=lambda: self.delete_schedule_item(idx)).pack(anchor="e", pady=(4, 0))

        row.bind("<Button-1>", show_trash)
        inner.bind("<Button-1>", show_trash)
        lbl.bind("<Button-1>", show_trash)

    def delete_schedule_item(self, index):
        if not self._ensure_logged_in():
            return
        if messagebox.askyesno("Delete", "Remove this item?"):
            data["schedule"].pop(index)
            save_user_data(current_user)
            if self.active_tab.get() == "events":
                self.refresh_events()
            else:
                self.refresh_study()

class QuizSubjectScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        title = ttk.Label(header, text="Smart Quiz", font=("Segoe UI", 20, "bold"))
        subtitle = ttk.Label(header, text="Choose a subject to practice", style="Muted.TLabel")
        title.pack(side="left")
        subtitle.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(HomeScreen))
        back_btn.pack(side="right")

        card = ttk.Frame(self, style="Panel.TFrame")
        card.pack(pady=10, padx=30, fill="both", expand=True)

        grid = ttk.Frame(card, style="Panel.TFrame")
        grid.pack(padx=16, pady=16, fill="both", expand=True)

        subjects = list(QUIZ_BANK.keys())
        for i, subject in enumerate(subjects):
            btn = ttk.Button(grid, text=subject, style="TButton",
                             command=lambda s=subject: self.select_subject(s))
            btn.grid(row=i // 3, column=i % 3, padx=10, pady=10, sticky="nsew")

        for i in range(3):
            grid.columnconfigure(i, weight=1)
        for i in range((len(subjects) + 2) // 3):
            grid.rowconfigure(i, weight=1)

    def select_subject(self, subject):
        if not self._ensure_logged_in():
            return
        self.app.quiz_subject = subject
        self.app.show_frame(QuizCategoryScreen)

class QuizCategoryScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        self.title_label = ttk.Label(header, text="Choose Topic", font=("Segoe UI", 20, "bold"))
        self.subtitle = ttk.Label(header, text="", style="Muted.TLabel")
        self.title_label.pack(side="left")
        self.subtitle.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(QuizSubjectScreen))
        back_btn.pack(side="right")

        self.card = ttk.Frame(self, style="Panel.TFrame")
        self.card.pack(pady=10, padx=30, fill="both", expand=True)

    def on_show(self):
        for child in self.card.winfo_children():
            child.destroy()

        subject = self.app.quiz_subject or "Quiz"
        self.subtitle.config(text=f"Subject: {subject}")

        grid = ttk.Frame(self.card, style="Panel.TFrame")
        grid.pack(padx=16, pady=16, fill="both", expand=True)

        categories = list(QUIZ_BANK[subject].keys())
        for i, cat in enumerate(categories):
            btn = ttk.Button(grid, text=cat, style="TButton",
                             command=lambda c=cat: self.select_category(c))
            btn.grid(row=i // 3, column=i % 3, padx=10, pady=10, sticky="nsew")

        for i in range(3):
            grid.columnconfigure(i, weight=1)
        for i in range((len(categories) + 2) // 3):
            grid.rowconfigure(i, weight=1)

    def select_category(self, category):
        if not self._ensure_logged_in():
            return
        self.app.quiz_category = category
        self.app.show_frame(QuizModeScreen)

class QuizModeScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        self.title_label = ttk.Label(header, text="Quiz Mode", font=("Segoe UI", 20, "bold"))
        self.subtitle = ttk.Label(header, text="", style="Muted.TLabel")
        self.title_label.pack(side="left")
        self.subtitle.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(QuizCategoryScreen))
        back_btn.pack(side="right")

        card = ttk.Frame(self, style="Panel.TFrame")
        card.pack(pady=10, padx=30, fill="both", expand=True)

        inner = ttk.Frame(card, style="Panel.TFrame")
        inner.place(relx=0.5, rely=0.5, anchor="center")

        ttk.Label(inner, text="Ready to start?", font=("Segoe UI", 12, "bold")).pack(pady=(0, 10))
        ttk.Button(inner, text="Start Quiz", style="Accent.TButton",
                   command=lambda: self.start_quiz(None)).pack(fill="x", pady=5)

    def on_show(self):
        subject = self.app.quiz_subject or ""
        category = self.app.quiz_category or ""
        self.subtitle.config(text=f"{subject} • {category}")

    def start_quiz(self, num_questions):
        if not self._ensure_logged_in():
            return
        subject = self.app.quiz_subject
        category = self.app.quiz_category
        base_questions = QUIZ_BANK[subject][category][:]
        random.shuffle(base_questions)
        questions = base_questions if num_questions is None else base_questions[:num_questions]

        gen_key = (subject, category)
        if gen_key in RANDOM_GENERATORS:
            for _ in range(10):
                q_text, ans = RANDOM_GENERATORS[gen_key]()
                questions.append({"q": q_text, "a": ans})

        random.shuffle(questions)
        self.app.quiz_questions = questions
        self.app.quiz_index = 0
        self.app.quiz_correct = 0
        self.app.show_frame(QuizQuestionScreen)

class QuizQuestionScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        self.title_label = ttk.Label(header, text="Quiz Question", font=("Segoe UI", 20, "bold"))
        self.progress_label = ttk.Label(header, text="", style="Muted.TLabel")
        self.title_label.pack(side="left")
        self.progress_label.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Quit Quiz", style="Accent.TButton",
                              command=self.quit_quiz)
        back_btn.pack(side="right")

        self.card = ttk.Frame(self, style="Card.TFrame")
        self.card.pack(pady=10, padx=30, fill="both", expand=True)

        self.question_label = ttk.Label(self.card, text="", wraplength=700,
                                        font=("Segoe UI", 13, "bold"))
        self.question_label.pack(pady=(20, 10), padx=20)

        self.answer_entry = ttk.Entry(self.card, width=40)
        self.answer_entry.pack(pady=5, padx=20)
        attach_placeholder(self.answer_entry, "Type your answer here")

        self.feedback_label = ttk.Label(self.card, text="", style="Muted.TLabel")
        self.feedback_label.pack(pady=(5, 10))

        btns = ttk.Frame(self.card, style="Card.TFrame")
        btns.pack(pady=20)

        ttk.Button(btns, text="Submit", style="TButton",
                   command=self.submit_answer).grid(row=0, column=0, padx=5)
        ttk.Button(btns, text="Skip", style="Accent.TButton",
                   command=self.skip_question).grid(row=0, column=1, padx=5)

    def on_show(self):
        self.show_current_question()

    def show_current_question(self):
        if not self._ensure_logged_in():
            return
        if self.app.quiz_index >= len(self.app.quiz_questions):
            self.finish_quiz()
            return
        q_obj = self.app.quiz_questions[self.app.quiz_index]
        self.question_label.config(text=q_obj["q"])
        self.answer_entry.delete(0, tk.END)
        attach_placeholder(self.answer_entry, "Type your answer here")
        self.feedback_label.config(text="")
        self.progress_label.config(
            text=f"Question {self.app.quiz_index + 1} of {len(self.app.quiz_questions)}"
        )

    def submit_answer(self):
        if not self._ensure_logged_in():
            return
        if self.app.quiz_index >= len(self.app.quiz_questions):
            self.finish_quiz()
            return
        user_ans = self.answer_entry.get().strip().lower()
        q_obj = self.app.quiz_questions[self.app.quiz_index]
        correct_ans = q_obj["a"].strip().lower()

        if user_ans and user_ans != "type your answer here" and user_ans == correct_ans:
            self.app.quiz_correct += 1
            self.feedback_label.config(text="✓ Correct!", foreground="#4ade80")
            self.app.pulse_frame(self.card)
        else:
            self.feedback_label.config(
                text=f"✗ Incorrect. Correct answer: {q_obj['a']}", foreground="#f97373"
            )
        self.app.quiz_index += 1
        self.after(700, self.show_current_question)

    def skip_question(self):
        if not self._ensure_logged_in():
            return
        self.app.quiz_index += 1
        self.show_current_question()

    def finish_quiz(self):
        total = len(self.app.quiz_questions)
        correct = self.app.quiz_correct
        wrong = total - correct
        data["analytics"]["tests_taken"] += 1
        data["analytics"]["questions_right"] += correct
        data["analytics"]["questions_wrong"] += wrong
        save_user_data(current_user)
        self.app.show_frame(QuizResultScreen, correct=correct, total=total)

    def quit_quiz(self):
        if messagebox.askyesno("Quit Quiz", "End this quiz and return to dashboard?"):
            self.app.show_frame(HomeScreen)

class QuizResultScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        title = ttk.Label(header, text="Quiz Results", font=("Segoe UI", 20, "bold"))
        title.pack(side="left")

        back_btn = ttk.Button(header, text="Back to Dashboard", style="Accent.TButton",
                              command=lambda: app.show_frame(HomeScreen))
        back_btn.pack(side="right")

        self.card = ttk.Frame(self, style="Card.TFrame")
        self.card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.4)

        self.summary_label = ttk.Label(self.card, text="", font=("Segoe UI", 13, "bold"))
        self.summary_label.pack(pady=(20, 10), padx=20)

        self.detail_label = ttk.Label(self.card, text="", style="Muted.TLabel")
        self.detail_label.pack(pady=(0, 20), padx=20)

        ttk.Button(self.card, text="Take Another Quiz", style="TButton",
                   command=lambda: app.show_frame(QuizSubjectScreen)).pack(
            pady=(0, 20), padx=20, fill="x")

    def on_show(self, correct=0, total=0):
        if total == 0:
            self.summary_label.config(text="No questions answered.")
            self.detail_label.config(text="")
            return
        pct = int((correct / total) * 100)
        self.summary_label.config(text=f"You scored {correct} / {total} ({pct}%)")
        if pct >= 80:
            msg = "Great job! You're really mastering this topic."
        elif pct >= 50:
            msg = "Nice work. A bit more practice and you'll nail it."
        else:
            msg = "Good effort. Use notes and flashcards to review, then try again."
        self.detail_label.config(text=msg)

class AnalyticsScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        title = ttk.Label(header, text="Analytics", font=("Segoe UI", 20, "bold"))
        subtitle = ttk.Label(header, text="See how your study time pays off", style="Muted.TLabel")
        title.pack(side="left")
        subtitle.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(HomeScreen))
        back_btn.pack(side="right")

        self.card = ttk.Frame(self, style="Card.TFrame")
        self.card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.6)

        self.tests_label = ttk.Label(self.card, text="", font=("Segoe UI", 12, "bold"))
        self.tests_label.pack(pady=(20, 5), padx=20, anchor="w")

        self.correct_label = ttk.Label(self.card, text="", style="Muted.TLabel")
        self.correct_label.pack(pady=2, padx=20, anchor="w")

        self.wrong_label = ttk.Label(self.card, text="", style="Muted.TLabel")
        self.wrong_label.pack(pady=2, padx=20, anchor="w")

        self.accuracy_label = ttk.Label(self.card, text="", style="Muted.TLabel")
        self.accuracy_label.pack(pady=(2, 10), padx=20, anchor="w")

        self.chart_canvas = None
        self.bar_canvas = None

    def draw_pie_chart(self, right, wrong):
        if self.chart_canvas:
            self.chart_canvas.get_tk_widget().destroy()
        df = pd.DataFrame({"Category": ["Correct", "Incorrect"], "Count": [right, wrong]})
        sns.set_style("whitegrid")
        fig, ax = plt.subplots(figsize=(4, 4), dpi=100)
        ax.pie(df["Count"], labels=df["Category"], autopct="%1.1f%%", startangle=90,
               colors=["#4CAF50", "#F44336"], wedgeprops={"width": 0.4, "edgecolor": "white"})
        ax.set_title("Answer Distribution", fontsize=12)
        self.chart_canvas = FigureCanvasTkAgg(fig, master=self.card)
        self.chart_canvas.draw()
        self.chart_canvas.get_tk_widget().pack(pady=10)

    def draw_accuracy_bar(self, acc):
        if self.bar_canvas:
            self.bar_canvas.get_tk_widget().destroy()
        fig, ax = plt.subplots(figsize=(4, 1.5), dpi=100)
        sns.barplot(x=[acc], y=["Accuracy"], palette=["#2196F3"], ax=ax)
        ax.set_xlim(0, 100)
        ax.set_xlabel("Percentage")
        ax.set_title("Overall Accuracy")
        self.bar_canvas = FigureCanvasTkAgg(fig, master=self.card)
        self.bar_canvas.draw()
        self.bar_canvas.get_tk_widget().pack(pady=5)

    def on_show(self):
        if not self._ensure_logged_in():
            return
        stats = data["analytics"]
        tests = stats["tests_taken"]
        right = stats["questions_right"]
        wrong = stats["questions_wrong"]
        total = right + wrong
        acc = int((right / total) * 100) if total > 0 else 0
        self.tests_label.config(text=f"Quizzes taken: {tests}")
        self.correct_label.config(text=f"Questions correct: {right}")
        self.wrong_label.config(text=f"Questions incorrect: {wrong}")
        self.accuracy_label.config(text=f"Overall accuracy: {acc}%")
        self.draw_pie_chart(right, wrong)
        self.draw_accuracy_bar(acc)

class HowToUseScreen(ttk.Frame):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        title = ttk.Label(header, text="How to Use Prime Time Studies", font=("Segoe UI", 20, "bold"))
        title.pack(side="left")

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(HomeScreen))
        back_btn.pack(side="right")

        scroll_frame = ScrollableFrame(self, style_name="TFrame")
        scroll_frame.pack(fill="both", expand=True, padx=30, pady=(0, 20))
        inner = scroll_frame.scrollable_frame

        sections = [
            ("🔐 Account", [
                "Create an account with a username and password that are each at least 8 characters long.",
                "Your data is saved automatically after every action.",
                "You can log out at any time from the sidebar menu. Your data will be there when you log back in.",
            ]),
            ("📝 Notes", [
                "Select your class from the dropdown (Math, Science, History, English, Art, or Computer Science).",
                "Type a question and answer, then click 'Add Q&A' to save your note.",
                "All your notes for the selected class appear at the bottom as cards.",
                "Click any note card to reveal a 🗑 Delete button — click it to remove that note.",
                "Notes you add here also appear as Flashcards for quick review.",
            ]),
            ("📅 Schedule & Study Planner", [
                "This screen has two tabs: 'Events & Clubs' and 'Study Blocks'.",
                "In Events & Clubs: enter an event/club name and the day of the week, then click 'Add Event'.",
                "In Study Blocks: pick a subject, set a time range (e.g. 4:00-4:30 PM), write your goal, then click 'Add Study Block'.",
                "Click any item in the list to reveal a 🗑 Delete button.",
                "Study blocks you add here will also appear in the Tasks screen.",
            ]),
            ("🧠 Smart Quiz", [
                "Select a subject, then pick a topic within that subject.",
                "Click 'Start Quiz' — questions are shuffled and some extra random questions are generated for math topics.",
                "Type your answer in the box and click 'Submit'. You'll get instant feedback.",
                "Click 'Skip' to skip a question without it counting as wrong.",
                "Your score, correct answers, and incorrect answers are saved to Analytics after each quiz.",
            ]),
            ("🃏 Flashcards", [
                "Select a subject from the dropdown to load the Q&A notes you saved in Notes.",
                "The card shows the Question side by default.",
                "Click 'Flip' to see the Answer.",
                "Use 'Next' and 'Previous' to move through your cards.",
                "Flashcards are automatically generated from your Notes — the more notes you add, the more cards you have.",
            ]),
            ("📊 Grades", [
                "Select a subject from the dropdown, enter the assignment or test name, your score, and the total points possible.",
                "Click 'Add Grade' — the app automatically calculates your percentage and letter grade (A through F).",
                "Grades are grouped by subject, each showing the subject average and letter grade at the top.",
                "The summary bar at the top shows your overall average, best subject, and total grade entries.",
                "Use the filter dropdown to view grades for a specific subject only.",
                "Click any grade entry to reveal the 🗑 Delete button to remove it.",
            ]),
            ("✅ Tasks", [
                "The Tasks screen automatically pulls your Study Blocks from the Schedule & Study Planner.",
                "Each task shows the subject, time, and goal.",
                "Check off tasks as you complete them to track your progress.",
                "Completed tasks are visually marked so you can see what's done at a glance.",
            ]),
            ("📊 Analytics", [
                "Shows the total number of quizzes you've taken.",
                "Displays total correct and incorrect answers across all quizzes.",
                "The pie chart breaks down your answer distribution (correct vs incorrect).",
                "The accuracy bar shows your overall percentage across all quiz sessions.",
            ]),
        ]

        for section_title, points in sections:
            sec_frame = ttk.Frame(inner, style="Card.TFrame")
            sec_frame.pack(fill="x", pady=6, padx=5)

            tk.Label(sec_frame, text=section_title, bg=CARD, fg=TEXT_MAIN,
                     font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=15, pady=(12, 4))

            for point in points:
                tk.Label(sec_frame, text=f"  •  {point}", bg=CARD, fg=TEXT_MUTED,
                         font=("Segoe UI", 10), anchor="w", justify="left",
                         wraplength=850).pack(anchor="w", padx=15, pady=2)

            tk.Label(sec_frame, text="", bg=CARD).pack(pady=4)

class FlashcardScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app
        self.current_index = 0
        self.current_cards = []
        self.show_answer = False

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        title = ttk.Label(header, text="Flashcards", font=("Segoe UI", 20, "bold"))
        subtitle = ttk.Label(header, text="Review Q&A notes as flashcards", style="Muted.TLabel")
        title.pack(side="left")
        subtitle.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(HomeScreen))
        back_btn.pack(side="right")

        card = ttk.Frame(self, style="Card.TFrame")
        card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.5)

        top = ttk.Frame(card, style="Card.TFrame")
        top.pack(pady=(20, 10), padx=20, fill="x")

        ttk.Label(top, text="Subject:").pack(side="left")
        self.subject_var = tk.StringVar(value="Math")
        ttk.OptionMenu(top, self.subject_var, "Math", *USER_DATA_TEMPLATE["notes"].keys(),
                       command=lambda _: self.load_cards()).pack(side="left", padx=10)

        self.counter_label = ttk.Label(card, text="", style="Muted.TLabel")
        self.counter_label.pack(pady=(0, 5))

        self.qa_label = ttk.Label(card, text="No flashcards yet.", wraplength=400,
                                  font=("Segoe UI", 12, "bold"))
        self.qa_label.pack(pady=(10, 10), padx=20)

        btns = ttk.Frame(card, style="Card.TFrame")
        btns.pack(pady=(0, 20))

        ttk.Button(btns, text="◀ Previous", style="TButton",
                   command=self.prev_card).grid(row=0, column=0, padx=5)
        ttk.Button(btns, text="Flip", style="Accent.TButton",
                   command=self.flip_card).grid(row=0, column=1, padx=5)
        ttk.Button(btns, text="Next ▶", style="TButton",
                   command=self.next_card).grid(row=0, column=2, padx=5)

    def on_show(self):
        self.load_cards()

    def load_cards(self):
        if not self._ensure_logged_in():
            return
        subject = self.subject_var.get()
        self.current_cards = data["notes"][subject][:]
        self.current_index = 0
        self.show_answer = False
        self.update_label()

    def update_label(self):
        if not self.current_cards:
            self.qa_label.config(text="No flashcards yet.\nAdd Q&A notes in the Notes section.")
            self.counter_label.config(text="")
            return
        self.counter_label.config(
            text=f"Card {self.current_index + 1} of {len(self.current_cards)}"
        )
        card = self.current_cards[self.current_index]
        if self.show_answer:
            self.qa_label.config(text=f"A: {card['answer']}")
        else:
            self.qa_label.config(text=f"Q: {card['question']}")

    def flip_card(self):
        if not self.current_cards:
            return
        self.show_answer = not self.show_answer
        self.update_label()

    def next_card(self):
        if not self.current_cards:
            return
        self.current_index = (self.current_index + 1) % len(self.current_cards)
        self.show_answer = False
        self.update_label()

    def prev_card(self):
        if not self.current_cards:
            return
        self.current_index = (self.current_index - 1) % len(self.current_cards)
        self.show_answer = False
        self.update_label()

class GradesScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        title = ttk.Label(header, text="Grades", font=("Segoe UI", 20, "bold"))
        subtitle = ttk.Label(header, text="Track your grades and GPA by subject", style="Muted.TLabel")
        title.pack(side="left")
        subtitle.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(HomeScreen))
        back_btn.pack(side="right")

        input_card = ttk.Frame(self, style="Panel.TFrame")
        input_card.pack(pady=(0, 10), padx=30, fill="x")

        row1 = ttk.Frame(input_card, style="Panel.TFrame")
        row1.pack(fill="x", padx=10, pady=(10, 5))

        ttk.Label(row1, text="Subject:").pack(side="left", padx=(0, 8))
        self.subject_var = tk.StringVar(value="Math")
        ttk.OptionMenu(row1, self.subject_var, "Math",
                       *USER_DATA_TEMPLATE["notes"].keys()).pack(side="left")

        row2 = ttk.Frame(input_card, style="Panel.TFrame")
        row2.pack(fill="x", padx=10, pady=5)

        self.assignment_entry = ttk.Entry(row2, width=30)
        self.assignment_entry.pack(side="left", padx=(0, 10))
        attach_placeholder(self.assignment_entry, "Assignment/Test name")

        self.grade_entry = ttk.Entry(row2, width=12)
        self.grade_entry.pack(side="left", padx=(0, 10))
        attach_placeholder(self.grade_entry, "Grade (e.g. 92)")

        self.max_entry = ttk.Entry(row2, width=12)
        self.max_entry.pack(side="left", padx=(0, 10))
        attach_placeholder(self.max_entry, "Out of (e.g. 100)")

        ttk.Button(input_card, text="Add Grade", style="TButton",
                   command=self.add_grade).pack(pady=(5, 10), padx=10, anchor="w")

        
        self.summary_frame = ttk.Frame(self, style="Panel.TFrame")
        self.summary_frame.pack(fill="x", padx=30, pady=(0, 8))

        self.summary_label = tk.Label(self.summary_frame, text="", bg=BG_PANEL,
                                      fg=TEXT_MUTED, font=("Segoe UI", 10))
        self.summary_label.pack(anchor="w", padx=12, pady=8)

        
        filter_row = ttk.Frame(self, style="TFrame")
        filter_row.pack(fill="x", padx=30, pady=(0, 6))

        ttk.Label(filter_row, text="Filter by subject:").pack(side="left", padx=(0, 8))
        self.filter_var = tk.StringVar(value="All")
        subjects_with_all = ["All"] + list(USER_DATA_TEMPLATE["notes"].keys())
        ttk.OptionMenu(filter_row, self.filter_var, "All", *subjects_with_all,
                       command=lambda _: self.refresh_grades()).pack(side="left")

        
        scroll_container = ttk.Frame(self, style="Panel.TFrame")
        scroll_container.pack(fill="both", expand=True, padx=30, pady=(0, 10))

        self.grades_scroll = ScrollableFrame(scroll_container, style_name="Panel.TFrame")
        self.grades_scroll.pack(fill="both", expand=True)
        self.grades_inner = self.grades_scroll.scrollable_frame

    def on_show(self):
        self.refresh_grades()

    def _letter_grade(self, pct):
        if pct >= 93: return "A", "#4ade80"
        if pct >= 90: return "A-", "#4ade80"
        if pct >= 87: return "B+", "#86efac"
        if pct >= 83: return "B", "#86efac"
        if pct >= 80: return "B-", "#86efac"
        if pct >= 77: return "C+", "#fbbf24"
        if pct >= 73: return "C", "#fbbf24"
        if pct >= 70: return "C-", "#fbbf24"
        if pct >= 67: return "D+", "#f97373"
        if pct >= 60: return "D", "#f97373"
        return "F", "#e53e3e"

    def add_grade(self):
        if not self._ensure_logged_in():
            return
        subject = self.subject_var.get()
        assignment = self.assignment_entry.get().strip()
        grade_str = self.grade_entry.get().strip()
        max_str = self.max_entry.get().strip()

        placeholders = {"Assignment/Test name", "Grade (e.g. 92)", "Out of (e.g. 100)"}
        if not assignment or not grade_str or not max_str:
            messagebox.showwarning("Error", "All fields are required.")
            return
        if assignment in placeholders or grade_str in placeholders or max_str in placeholders:
            messagebox.showwarning("Error", "All fields are required.")
            return

        try:
            grade_val = float(grade_str)
            max_val = float(max_str)
            if max_val <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Error", "Grade and max score must be valid numbers.")
            return

        pct = round((grade_val / max_val) * 100, 1)
        letter, _ = self._letter_grade(pct)

        data["grades"].append({
            "subject": subject,
            "assignment": assignment,
            "grade": grade_val,
            "max": max_val,
            "pct": pct,
            "letter": letter,
            "date": datetime.now().strftime("%Y-%m-%d")
        })
        save_user_data(current_user)

        
        self.assignment_entry.delete(0, tk.END)
        self.grade_entry.delete(0, tk.END)
        self.max_entry.delete(0, tk.END)
        attach_placeholder(self.assignment_entry, "Assignment/Test name")
        attach_placeholder(self.grade_entry, "Grade (e.g. 92)")
        attach_placeholder(self.max_entry, "Out of (e.g. 100)")

        self.refresh_grades()

    def refresh_grades(self):
        if not self._ensure_logged_in():
            return
        for widget in self.grades_inner.winfo_children():
            widget.destroy()

        all_grades = data.get("grades", [])
        filter_subj = self.filter_var.get()
        filtered = all_grades if filter_subj == "All" else [
            g for g in all_grades if g["subject"] == filter_subj
        ]

        
        if all_grades:
            overall_pct = sum(g["pct"] for g in all_grades) / len(all_grades)
            overall_letter, _ = self._letter_grade(overall_pct)
            by_subject = {}
            for g in all_grades:
                by_subject.setdefault(g["subject"], []).append(g["pct"])
            subject_avgs = {s: round(sum(v) / len(v), 1) for s, v in by_subject.items()}
            best_subj = max(subject_avgs, key=subject_avgs.get)
            self.summary_label.config(
                text=f"Overall average: {overall_pct:.1f}%  ({overall_letter})   |   "
                     f"Best subject: {best_subj} ({subject_avgs[best_subj]}%)   |   "
                     f"Total entries: {len(all_grades)}"
            )
        else:
            self.summary_label.config(text="No grades yet.")

        if not filtered:
            tk.Label(self.grades_inner,
                     text="No grades to show. Add one above!",
                     bg=BG_PANEL, fg=TEXT_MUTED, font=("Segoe UI", 10)).pack(pady=10, padx=10)
            return

        grouped = {}
        for g in filtered:
            grouped.setdefault(g["subject"], []).append(g)

        for subject, entries in grouped.items():
            subj_avg = sum(e["pct"] for e in entries) / len(entries)
            subj_letter, subj_color = self._letter_grade(subj_avg)


            subj_header = tk.Frame(self.grades_inner, bg=BG_PANEL)
            subj_header.pack(fill="x", padx=5, pady=(10, 2))

            tk.Label(subj_header, text=subject, bg=BG_PANEL, fg=TEXT_MAIN,
                     font=("Segoe UI", 11, "bold")).pack(side="left", padx=8)
            tk.Label(subj_header, text=f"Avg: {subj_avg:.1f}%  {subj_letter}",
                     bg=BG_PANEL, fg=subj_color,
                     font=("Segoe UI", 10, "bold")).pack(side="left", padx=8)

            for i, entry in enumerate(entries):
                real_idx = next(j for j, g in enumerate(data["grades"]) if g is entry)
                self._make_grade_row(real_idx, entry)

    def _make_grade_row(self, index, entry):
        letter, color = self._letter_grade(entry["pct"])

        row = tk.Frame(self.grades_inner, bg=CARD, cursor="hand2")
        row.pack(fill="x", pady=2, padx=5)

        inner = tk.Frame(row, bg=CARD)
        inner.pack(fill="x", padx=10, pady=8)


        left = tk.Frame(inner, bg=CARD)
        left.pack(side="left", fill="x", expand=True)

        tk.Label(left, text=entry["assignment"], bg=CARD, fg=TEXT_MAIN,
                 font=("Segoe UI", 10, "bold"), anchor="w").pack(anchor="w")
        tk.Label(left, text=entry.get("date", ""), bg=CARD, fg=TEXT_MUTED,
                 font=("Segoe UI", 9), anchor="w").pack(anchor="w")


        right = tk.Frame(inner, bg=CARD)
        right.pack(side="right")

        tk.Label(right, text=f"{entry['grade']}/{entry['max']}  ({entry['pct']}%)",
                 bg=CARD, fg=TEXT_MUTED, font=("Segoe UI", 10)).pack(side="left", padx=(0, 10))
        tk.Label(right, text=letter, bg=CARD, fg=color,
                 font=("Segoe UI", 12, "bold")).pack(side="left", padx=(0, 8))

        def show_trash(e, idx=index, inn=inner):
            for w in inn.winfo_children():
                if isinstance(w, tk.Button):
                    w.destroy()
            tk.Button(inn, text="🗑", bg="#e53e3e", fg="white",
                      font=("Segoe UI", 10), bd=0, padx=6, pady=2,
                      cursor="hand2",
                      command=lambda: self.delete_grade(idx)).pack(side="right", padx=(0, 4))

        row.bind("<Button-1>", show_trash)
        inner.bind("<Button-1>", show_trash)
        left.bind("<Button-1>", show_trash)
        right.bind("<Button-1>", show_trash)

    def delete_grade(self, index):
        if not self._ensure_logged_in():
            return
        if messagebox.askyesno("Delete Grade", "Remove this grade entry?"):
            data["grades"].pop(index)
            save_user_data(current_user)
            self.refresh_grades()



class TasksScreen(ttk.Frame, RequiresLoginMixin):
    def __init__(self, parent, app: StudentApp):
        super().__init__(parent, style="TFrame")
        self.app = app

        header = ttk.Frame(self, style="TFrame")
        header.pack(fill="x", pady=20, padx=30)

        title = ttk.Label(header, text="Tasks", font=("Segoe UI", 20, "bold"))
        subtitle = ttk.Label(header, text="Your study blocks — check them off as you complete them",
                             style="Muted.TLabel")
        title.pack(side="left")
        subtitle.pack(side="left", padx=(10, 0))

        back_btn = ttk.Button(header, text="Back", style="Accent.TButton",
                              command=lambda: app.show_frame(HomeScreen))
        back_btn.pack(side="right")

        info = ttk.Frame(self, style="Panel.TFrame")
        info.pack(fill="x", padx=30, pady=(0, 10))

        tk.Label(info, text="  💡  Tasks are pulled from your Study Blocks in Schedule & Planner. "
                              "Add more study blocks there to see them here.",
                 bg=BG_PANEL, fg=TEXT_MUTED, font=("Segoe UI", 10),
                 anchor="w", justify="left").pack(fill="x", padx=10, pady=8)

        
        self.progress_frame = ttk.Frame(self, style="TFrame")
        self.progress_frame.pack(fill="x", padx=30, pady=(0, 8))
        self.progress_label = ttk.Label(self.progress_frame, text="", style="Muted.TLabel")
        self.progress_label.pack(anchor="w")

        
        scroll_container = ttk.Frame(self, style="Panel.TFrame")
        scroll_container.pack(fill="both", expand=True, padx=30, pady=(0, 20))

        self.tasks_scroll = ScrollableFrame(scroll_container, style_name="Panel.TFrame")
        self.tasks_scroll.pack(fill="both", expand=True)
        self.tasks_inner = self.tasks_scroll.scrollable_frame

    def on_show(self):
        self.refresh_tasks()

    def refresh_tasks(self):
        if not self._ensure_logged_in():
            return
        for widget in self.tasks_inner.winfo_children():
            widget.destroy()

        study_items = [item for item in data["schedule"] if item.get("type") == "study"]

        if not study_items:
            tk.Label(self.tasks_inner,
                     text="No study tasks yet.\nGo to Schedule & Planner → Study Blocks to add some.",
                     bg=BG_PANEL, fg=TEXT_MUTED, font=("Segoe UI", 10),
                     justify="center").pack(pady=20, padx=10)
            self.progress_label.config(text="")
            return

        total = len(study_items)
        done = sum(1 for item in study_items if item.get("done", False))
        self.progress_label.config(text=f"Progress: {done} / {total} tasks completed")

        for item in study_items:
            self._make_task_row(item)

    def _make_task_row(self, item):
        is_done = item.get("done", False)

        row = tk.Frame(self.tasks_inner, bg=CARD if not is_done else "#1a2a1a")
        row.pack(fill="x", pady=3, padx=5)

        inner = tk.Frame(row, bg=CARD if not is_done else "#1a2a1a")
        inner.pack(fill="x", padx=10, pady=10)

        check_var = tk.BooleanVar(value=is_done)

        def toggle_done(item=item):
            item["done"] = not item.get("done", False)
            save_user_data(current_user)
            self.refresh_tasks()

        
        check_text = "✅" if is_done else "⬜"
        check_btn = tk.Button(inner, text=check_text, bg=CARD if not is_done else "#1a2a1a",
                              fg=TEXT_MAIN, font=("Segoe UI", 14), bd=0, cursor="hand2",
                              command=toggle_done)
        check_btn.pack(side="left", padx=(0, 10))

        text_color = "#4ade80" if is_done else TEXT_MAIN
        subject_lbl = tk.Label(inner, text=f"{item['subject']}",
                               bg=CARD if not is_done else "#1a2a1a", fg=ACCENT,
                               font=("Segoe UI", 10, "bold"))
        subject_lbl.pack(side="left")

        detail_lbl = tk.Label(inner, text=f"  {item['time']}  —  {item['goal']}",
                              bg=CARD if not is_done else "#1a2a1a", fg=text_color,
                              font=("Segoe UI", 10))
        detail_lbl.pack(side="left")

        if is_done:
            done_lbl = tk.Label(inner, text="  ✓ Done", bg="#1a2a1a", fg="#4ade80",
                                font=("Segoe UI", 9, "bold"))
            done_lbl.pack(side="right")

if __name__ == "__main__":
    app = StudentApp()
    app.mainloop()

