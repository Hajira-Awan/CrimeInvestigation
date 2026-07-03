#!/usr/bin/env python3

# ECHOES OF CRIME — Python GUI
# CustomTkinter frontend + C++ backend (crime_system.exe)
# All data is stored and managed by the C++ backend.
# Python only handles display and user interaction.

import customtkinter as ctk
import subprocess
import os
import json
from datetime import datetime
try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False
import time


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# Colors
BG_DARK = "#0a0a0f"
BG_SIDEBAR = "#0f0f18"
BG_PANEL = "#12121c"
BG_CARD = "#1a1a28"
BG_CARD2 = "#1e1e2e"
RED = "#c41e1e"
RED_HOVER = "#e02020"
RED_DARK = "#8b0000"
WHITE = "#f0f0f0"
GRAY = "#a0a0b0"
DARK_GRAY = "#505060"
GREEN = "#28a745"
YELLOW = "#ffc107"
BLUE = "#1e90ff"
PURPLE = "#9b59b6"


EXE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crime_system.exe")


# PYTHON MIRROR CLASSES
# These demonstrate OOP in Python as well

class Person:
    # abstract base class
    def __init__(self, id, name, contact):
        self._id = id
        self._name = name
        self._contact = contact

    def get_id(self): return self._id
    def get_name(self): return self._name
    def get_contact(self): return self._contact

    def describe(self):
        raise NotImplementedError  


class Detective(Person):
    def __init__(self, id, name, contact, rank, cases_solved):
        super().__init__(id, name, contact)
        self._rank = rank
        self._cases_solved = cases_solved

    def get_rank(self): return self._rank
    def get_cases_solved(self): return self._cases_solved

    def describe(self):
        return f"[DETECTIVE] ID:{self._id} | {self._name} | {self._rank} | Cases:{self._cases_solved}"


class ForensicExpert(Person):
    def __init__(self, id, name, contact, specialization):
        super().__init__(id, name, contact)
        self._specialization = specialization

    def get_specialization(self): return self._specialization

    def describe(self):
        return f"[EXPERT] ID:{self._id} | {self._name} | {self._specialization}"


class Suspect:
    def __init__(self, id, name, description, status):
        self._id = id
        self._name = name
        self._description = description
        self._status = status

    def get_id(self): return self._id
    def get_name(self): return self._name
    def get_description(self): return self._description
    def get_status(self): return self._status
    def set_status(self, s): self._status = s

    def display(self):
        return f"ID:{self._id} | {self._name} | {self._status} | {self._description}"


class Evidence:
    def __init__(self, id, type_, details, location):
        self._id = id
        self._type = type_
        self._details = details
        self._location = location

    def get_id(self): return self._id
    def get_type(self): return self._type
    def get_details(self): return self._details
    def get_location(self): return self._location

    def display(self):
        return f"ID:{self._id} | {self._type} | {self._location} | {self._details}"


class Case:
    # Composition with Detective, Suspects, Evidence
    def __init__(self, id, title, crime_type, date, status):
        self._id = id
        self._title = title
        self._crime_type = crime_type
        self._date = date
        self._status = status
        self._assigned_detective = None 
        self._suspects = []  
        self._evidences = [] 

    def get_id(self): return self._id
    def get_title(self): return self._title
    def get_crime_type(self): return self._crime_type
    def get_date(self): return self._date
    def get_status(self): return self._status
    def set_status(self, s): self._status = s

    def assign_detective(self, d): self._assigned_detective = d
    def add_suspect(self, s): self._suspects.append(s)
    def add_evidence(self, e): self._evidences.append(e)

    def get_detective(self): return self._assigned_detective
    def get_suspects(self): return self._suspects
    def get_evidences(self): return self._evidences


class InvestigationSystem:
    # Manages all data in Python with save/load to data.json
    def __init__(self):
        self.cases = []
        self.detectives = []
        self.experts = []
        self.suspects = []
        self.evidences = []

        self._case_counter = 1
        self._detective_counter = 1
        self._expert_counter = 1
        self._suspect_counter = 1
        self._evidence_counter = 1

        self._activity_log = [] 
        self.load_data()


    def _log(self, msg, color="green"):
        self._activity_log.insert(0, {
            "msg": msg,
            "time": datetime.now().strftime("%I:%M %p"),
            "color": color
        })
        if len(self._activity_log) > 20:
            self._activity_log.pop()

    def get_activity(self): return self._activity_log[:8]


    def add_case(self, title, crime_type, date, status):
        c = Case(self._case_counter, title, crime_type, date, status)
        self._case_counter += 1
        self.cases.append(c)
        self._log(f"New case added: {title}", "yellow")
        self.save_data()
        return c


    def update_case_status(self, case_id, new_status):
        for c in self.cases:
            if c.get_id() == case_id:
                c.set_status(new_status)
                self._log(f"Case #{case_id} status → {new_status}", "blue")
                self.save_data()
                return True
        return False

    def assign_detective(self, case_id, detective_id):
        c = self.find_case(case_id)
        d = self.find_detective(detective_id)
        if c and d:
            c.assign_detective(d)
            self._log(f"Detective {d.get_name()} assigned to case #{case_id}", "green")
            self.save_data()
            return True
        return False


    def link_suspect(self, case_id, suspect_id):
        c = self.find_case(case_id)
        s = self.find_suspect(suspect_id)
        if c and s:
            c.add_suspect(s)
            self._log(f"Suspect {s.get_name()} linked to case #{case_id}", "red")
            self.save_data()
            return True
        return False

    def link_evidence(self, case_id, evidence_id):
        c = self.find_case(case_id)
        e = self.find_evidence(evidence_id)
        if c and e:
            c.add_evidence(e)
            self._log(f"Evidence #{evidence_id} linked to case #{case_id}", "purple")
            self.save_data()
            return True
        return False

    def add_detective(self, name, contact, rank, cases_solved):
        d = Detective(self._detective_counter, name, contact, rank, int(cases_solved))
        self._detective_counter += 1
        self.detectives.append(d)
        self._log(f"New detective added: {name}", "green")
        self.save_data()
        return d


    def add_expert(self, name, contact, specialization):
        e = ForensicExpert(self._expert_counter, name, contact, specialization)
        self._expert_counter += 1
        self.experts.append(e)
        self._log(f"Forensic Expert added: {name}", "green")
        self.save_data()
        return e

    def add_suspect(self, name, description, status):
        s = Suspect(self._suspect_counter, name, description, status)
        self._suspect_counter += 1
        self.suspects.append(s)
        self._log(f"Suspect added: {name}", "red")
        self.save_data()
        return s

    def update_suspect_status(self, suspect_id, new_status):
        s = self.find_suspect(suspect_id)
        if s:
            s.set_status(new_status)
            self._log(f"Suspect #{suspect_id} status → {new_status}", "blue")
            self.save_data()
            return True
        return False


    def add_evidence(self, type_, details, location):
        e = Evidence(self._evidence_counter, type_, details, location)
        self._evidence_counter += 1
        self.evidences.append(e)
        self._log(f"Evidence uploaded: {type_}", "purple")
        self.save_data()
        return e

    def find_case(self, id_):
        for c in self.cases:
            if c.get_id() == id_: return c
        return None

    def find_detective(self, id_):
        for d in self.detectives:
            if d.get_id() == id_: return d
        return None

    def find_suspect(self, id_):
        for s in self.suspects:
            if s.get_id() == id_: return s
        return None

    def find_evidence(self, id_):
        for e in self.evidences:
            if e.get_id() == id_: return e
        return None

    def total_cases(self): return len(self.cases)
    def open_cases(self): return sum(1 for c in self.cases if "open" in c.get_status().lower() or "investigation" in c.get_status().lower())
    def closed_cases(self): return sum(1 for c in self.cases if "closed" in c.get_status().lower())
    def total_suspects(self): return len(self.suspects)
    def total_evidence(self): return len(self.evidences)


    def save_data(self):
        data = {
            "counters": {
                "case": self._case_counter,
                "detective": self._detective_counter,
                "expert": self._expert_counter,
                "suspect": self._suspect_counter,
                "evidence": self._evidence_counter
            },
            "detectives": [{"id": d.get_id(), "name": d.get_name(),
                             "contact": d.get_contact(), "rank": d.get_rank(),
                             "cases_solved": d.get_cases_solved()} for d in self.detectives],
            "experts": [{"id": e.get_id(), "name": e.get_name(),
                         "contact": e.get_contact(), "specialization": e.get_specialization()} for e in self.experts],
            "suspects": [{"id": s.get_id(), "name": s.get_name(),
                          "description": s.get_description(), "status": s.get_status()} for s in self.suspects],
            "evidences": [{"id": e.get_id(), "type": e.get_type(),
                           "details": e.get_details(), "location": e.get_location()} for e in self.evidences],
            "cases": [{"id": c.get_id(), "title": c.get_title(),
                       "crime_type": c.get_crime_type(), "date": c.get_date(),
                       "status": c.get_status(),
                       "detective_id": c.get_detective().get_id() if c.get_detective() else None,
                       "suspect_ids": [s.get_id() for s in c.get_suspects()],
                       "evidence_ids": [e.get_id() for e in c.get_evidences()]} for c in self.cases],
            "activity": self._activity_log
        }
        with open("data_py.json", "w") as f:
            json.dump(data, f, indent=2)

    def load_data(self):
        if not os.path.exists("data_py.json"):
            return
        try:
            with open("data_py.json", "r") as f:
                data = json.load(f)

            c = data.get("counters", {})
            self._case_counter = c.get("case", 1)
            self._detective_counter = c.get("detective", 1)
            self._expert_counter = c.get("expert", 1)
            self._suspect_counter = c.get("suspect", 1)
            self._evidence_counter = c.get("evidence", 1)

            for d in data.get("detectives", []):
                self.detectives.append(Detective(d["id"], d["name"], d["contact"], d["rank"], d["cases_solved"]))
            for e in data.get("experts", []):
                self.experts.append(ForensicExpert(e["id"], e["name"], e["contact"], e["specialization"]))
            for s in data.get("suspects", []):
                self.suspects.append(Suspect(s["id"], s["name"], s["description"], s["status"]))
            for e in data.get("evidences", []):
                self.evidences.append(Evidence(e["id"], e["type"], e["details"], e["location"]))
            for case_data in data.get("cases", []):
                ca = Case(case_data["id"], case_data["title"],
                          case_data["crime_type"], case_data["date"], case_data["status"])
                if case_data.get("detective_id"):
                    d = self.find_detective(case_data["detective_id"])
                    if d: ca.assign_detective(d)
                for sid in case_data.get("suspect_ids", []):
                    s = self.find_suspect(sid)
                    if s: ca.add_suspect(s)
                for eid in case_data.get("evidence_ids", []):
                    e = self.find_evidence(eid)
                    if e: ca.add_evidence(e)
                self.cases.append(ca)

            self._activity_log = data.get("activity", [])
        except (FileNotFoundError, json.JSONDecodeError) as ex:
            print(f"Load error: {ex}")


# GUI HELPER CLASSES

class AnimationManager:
    @staticmethod
    def slide_in(widget, step=0.08, current_x=None):
        if current_x is None:
            current_x = 1.0
            widget.place(relx=current_x, rely=0, relwidth=1, relheight=1)
        
        if current_x > 0:
            new_x = max(0, current_x - step)
            widget.place(relx=new_x, rely=0, relwidth=1, relheight=1)
            widget.after(15, lambda: AnimationManager.slide_in(widget, step, new_x))

class AnimatedCounter(ctk.CTkLabel):
    def __init__(self, master, target_value, duration=600, **kwargs):
        super().__init__(master, text="0", **kwargs)
        self.target = target_value
        self.duration = duration
        self.current = 0
        self.step_time = 20
        self.steps = max(1, self.duration // self.step_time)
        self.increment = self.target / self.steps if self.steps > 0 else self.target
        self.animate()

    def animate(self):
        if self.current < self.target:
            self.current += self.increment
            if self.current > self.target:
                self.current = self.target
            self.configure(text=str(int(self.current)))
            self.after(self.step_time, self.animate)
        else:
            self.configure(text=str(self.target))

class ToastNotification(ctk.CTkFrame):
    def __init__(self, master, message, color=GREEN, **kwargs):
        super().__init__(master, fg_color=color, corner_radius=8, **kwargs)
        self.place(relx=0.5, rely=0.95, anchor="s")
        ctk.CTkLabel(self, text=message, font=("Arial", 12, "bold"), text_color="white").pack(padx=20, pady=10)
        self.master = master
        self.master.after(3000, self.fade_out)
        
    def fade_out(self):
        self.destroy()

# GUI APPLICATION

class EchoesOfCrimeApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.sys = InvestigationSystem()

        self.title("Echoes of Crime  —  Crime Investigation System")
        self.geometry("1400x800")
        self.minsize(1200, 700)
        self.configure(fg_color=BG_DARK)
        self.state("zoomed")

        self._selected_case_id = None
        self._selected_suspect_id = None

        try:
            if HAS_PIL:
                self.img_splash = ctk.CTkImage(Image.open("assets/splash.png"), size=(600, 400))
                self.img_fingerprint = ctk.CTkImage(Image.open("assets/fingerprint.png"), size=(40, 40))
            else:
                self.img_splash = None
                self.img_fingerprint = None
        except Exception:
            self.img_splash = None
            self.img_fingerprint = None

        self._build_layout()
        self._show_splash()

    def _show_splash(self):
        self._clear_content()
        self.splash_frame = ctk.CTkFrame(self.content, fg_color=BG_DARK, corner_radius=0)
        self.splash_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(self.splash_frame, text="ECHOES OF CRIME", font=("Arial Black", 30), text_color=WHITE).pack(expand=True)
            
        self.load_bar = ctk.CTkProgressBar(self.splash_frame, width=400, fg_color=BG_CARD, progress_color=RED)
        self.load_bar.pack(pady=40)
        self.load_bar.set(0)
        
        self.splash_progress = 0
        self._animate_splash()

    def _animate_splash(self):
        if not self.splash_frame.winfo_exists():
            return
        if self.splash_progress <= 1.0:
            self.load_bar.set(self.splash_progress)
            self.splash_progress += 0.05
            self.after(40, self._animate_splash)
        else:
            self.after(200, self.splash_frame.destroy)
            self.after(200, self._show_home)

    def _build_layout(self):
        self.sidebar = ctk.CTkFrame(self, fg_color=BG_SIDEBAR, width=240, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.content = ctk.CTkFrame(self, fg_color=BG_PANEL, corner_radius=0)
        self.content.pack(side="right", fill="both", expand=True)

        self._build_sidebar()

    def _build_sidebar(self):
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color=BG_DARK, corner_radius=0, height=140)
        logo_frame.pack(fill="x")
        logo_frame.pack_propagate(False)

        badge = ctk.CTkFrame(logo_frame, fg_color=RED, width=60, height=60, corner_radius=30)
        badge.place(relx=0.5, y=30, anchor="n")
        ctk.CTkLabel(badge, text="🔍", font=("Arial", 24)).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(logo_frame, text="ECHOES OF CRIME", font=("Arial Black", 13, "bold"), text_color=WHITE).place(relx=0.5, y=100, anchor="center")
        ctk.CTkLabel(logo_frame, text="INVESTIGATE. ANALYZE. RESOLVE.", font=("Arial", 8), text_color=GRAY).place(relx=0.5, y=118, anchor="center")

        ctk.CTkFrame(self.sidebar, fg_color=RED, height=2, corner_radius=0).pack(fill="x")


        nav_items = [
            ("🏠", "HOME", self._show_home),
            ("📁", "CASES", self._show_cases),
            ("👤", "PERSONNEL", self._show_personnel),
            ("🔍", "SUSPECTS", self._show_suspects),
            ("🔬", "EVIDENCE", self._show_evidence),
            ("📊", "REPORTS", self._show_reports),
        ]

        self._nav_buttons = {}
        nav_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        nav_frame.pack(fill="x", pady=10)

        self.selection_indicator = ctk.CTkFrame(self.sidebar, fg_color=RED, width=4, height=48, corner_radius=0)
        self.selection_indicator.place(x=0, y=-100) # Hide initially

        for icon, label, cmd in nav_items:
            btn = ctk.CTkButton(
                nav_frame,
                text=f"  {icon}  {label}",
                font=("Arial", 13, "bold"),
                fg_color="transparent",
                hover_color=RED_DARK,
                text_color=GRAY,
                anchor="w",
                height=48,
                corner_radius=0,
                command=cmd
            )
            btn.pack(fill="x", padx=0, pady=1)
            self._nav_buttons[label] = btn

        bottom = ctk.CTkFrame(self.sidebar, fg_color=BG_DARK, corner_radius=0)
        bottom.pack(side="bottom", fill="x", pady=0)
        ctk.CTkFrame(bottom, fg_color=DARK_GRAY, height=1, corner_radius=0).pack(fill="x")

        user_row = ctk.CTkFrame(bottom, fg_color="transparent")
        user_row.pack(fill="x", padx=12, pady=10)

        avatar = ctk.CTkFrame(user_row, fg_color=RED, width=36, height=36, corner_radius=18)
        avatar.pack(side="left")
        ctk.CTkLabel(avatar, text="👮", font=("Arial", 16)).place(relx=0.5, rely=0.5, anchor="center")

        info = ctk.CTkFrame(user_row, fg_color="transparent")
        info.pack(side="left", padx=8)
        ctk.CTkLabel(info, text="Detective Admin", font=("Arial", 11, "bold"), text_color=WHITE).pack(anchor="w")
        
        self.status_label = ctk.CTkLabel(info, text="● ONLINE", font=("Arial", 9), text_color=GREEN)
        self.status_label.pack(anchor="w")
        self.pulse_state = True
        self._pulse_status()

        ctk.CTkLabel(bottom, text="v2.0  |  OOP PROJECT", font=("Arial", 9), text_color=DARK_GRAY).pack(pady=(0, 8))
        
    def _pulse_status(self):
        if self.pulse_state:
            self.status_label.configure(text_color="#004d00") # Dark green
        else:
            self.status_label.configure(text_color=GREEN) # Bright green
            
        self.pulse_state = not self.pulse_state
        self.after(800, self._pulse_status)

    def _animate_indicator(self, target_y):
        current_y = float(self.selection_indicator.place_info().get('y', -100))
        if abs(current_y - target_y) > 1:
            # move towards target
            new_y = current_y + (target_y - current_y) * 0.2
            self.selection_indicator.place(x=0, y=new_y)
            self.after(15, lambda: self._animate_indicator(target_y))
        else:
            self.selection_indicator.place(x=0, y=target_y)

    def _set_active_nav(self, label):
        for name, btn in self._nav_buttons.items():
            if name == label:
                btn.configure(fg_color=RED, text_color=WHITE)
                # Animate indicator to this button's relative y position in sidebar
                # We need to wait for idle so geometry is updated
                self.after(50, lambda b=btn: self._animate_indicator(b.winfo_y() + b.master.winfo_y()))
            else:
                btn.configure(fg_color="transparent", text_color=GRAY)

    def _clear_content(self):
        for w in self.content.winfo_children():
            w.destroy()

    def _make_header(self, title, subtitle=""):
        hdr = ctk.CTkFrame(self.content, fg_color=BG_DARK, height=75, corner_radius=0)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)

        ctk.CTkFrame(hdr, fg_color=RED, height=3, corner_radius=0).pack(side="bottom", fill="x")

        left = ctk.CTkFrame(hdr, fg_color="transparent")
        left.pack(side="left", padx=20, pady=10)
        ctk.CTkLabel(left, text=title, font=("Arial Black", 22, "bold"), text_color=WHITE).pack(anchor="w")
        if subtitle:
            ctk.CTkLabel(left, text=subtitle, font=("Arial", 11), text_color=GRAY).pack(anchor="w")


        quote = ctk.CTkFrame(hdr, fg_color=BG_CARD, corner_radius=8)
        quote.pack(side="right", padx=20, pady=12)
        ctk.CTkLabel(quote, text='❝  Every clue tells a story.\n    Every case demands justice.',
                     font=("Arial", 10, "italic"), text_color=GRAY, justify="left").pack(padx=14, pady=8)

    def show_toast(self, message, color=GREEN):
        ToastNotification(self, message, color=color)

    def bind_hover(self, widget, normal_color, hover_color):
        widget.bind("<Enter>", lambda e: widget.configure(fg_color=hover_color))
        widget.bind("<Leave>", lambda e: widget.configure(fg_color=normal_color))

    def _stat_card(self, parent, icon, label, value, sub, accent):
        card = ctk.CTkFrame(parent, fg_color=BG_CARD, corner_radius=10)
        card.pack(side="left", expand=True, fill="both", padx=5)
        self.bind_hover(card, BG_CARD, BG_CARD2)

        top = ctk.CTkFrame(card, fg_color="transparent")
        top.pack(fill="x", padx=14, pady=(14, 4))

        ico = ctk.CTkFrame(top, fg_color=accent, width=42, height=42, corner_radius=8)
        ico.pack(side="left")
        
        # Use image if available for certain icons
        if hasattr(self, 'img_fingerprint') and self.img_fingerprint and icon == "🔬":
            ctk.CTkLabel(ico, text="", image=self.img_fingerprint).place(relx=0.5, rely=0.5, anchor="center")
        else:
            ctk.CTkLabel(ico, text=icon, font=("Arial", 20)).place(relx=0.5, rely=0.5, anchor="center")

        right = ctk.CTkFrame(top, fg_color="transparent")
        right.pack(side="left", padx=10)
        ctk.CTkLabel(right, text=label, font=("Arial", 10), text_color=GRAY).pack(anchor="w")
        
        val_lbl = AnimatedCounter(right, target_value=value, duration=800, font=("Arial Black", 26, "bold"), text_color=WHITE)
        val_lbl.pack(anchor="w")
        
        ctk.CTkLabel(right, text=sub, font=("Arial", 9), text_color=GRAY).pack(anchor="w")

        ctk.CTkFrame(card, fg_color=accent, height=3, corner_radius=0).pack(side="bottom", fill="x")
        return card


    def _show_home(self):
        self._clear_content()
        self._set_active_nav("HOME")
        self._make_header("ECHOES OF CRIME", "Crime Investigation Management System")

        scroll = ctk.CTkScrollableFrame(self.content, fg_color="transparent", corner_radius=0)
        AnimationManager.slide_in(scroll)

        welcome_frame = ctk.CTkFrame(scroll, fg_color=BG_CARD, corner_radius=0, height=80)
        welcome_frame.pack(fill="x", padx=20, pady=(15, 0))
        welcome_frame.pack_propagate(False)
        ctk.CTkLabel(welcome_frame, text="WELCOME, DETECTIVE", font=("Arial Black", 20, "bold"), text_color=WHITE).place(x=20, y=12)
        ctk.CTkLabel(welcome_frame, text="Select a module from the dashboard or sidebar to begin.", font=("Arial", 12), text_color=GRAY).place(x=20, y=44)
        ctk.CTkFrame(welcome_frame, fg_color=RED, width=60, height=3, corner_radius=2).place(x=20, y=38)

        stats_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        stats_frame.pack(fill="x", padx=20, pady=15)

        self._stat_card(stats_frame, "📁", "TOTAL CASES",   self.sys.total_cases(),   "All Cases",           RED)
        self._stat_card(stats_frame, "📋", "OPEN CASES",    self.sys.open_cases(),    "Under Investigation", YELLOW)
        self._stat_card(stats_frame, "✅", "SOLVED CASES",  self.sys.closed_cases(),  "Closed Cases",        GREEN)
        self._stat_card(stats_frame, "👤", "SUSPECTS",      self.sys.total_suspects(),"Total Suspects",      PURPLE)
        self._stat_card(stats_frame, "🔬", "EVIDENCE",      self.sys.total_evidence(),"Total Evidence Items",BLUE)

        mid = ctk.CTkFrame(scroll, fg_color="transparent")
        mid.pack(fill="both", expand=True, padx=20, pady=5)


        cards_frame = ctk.CTkFrame(mid, fg_color="transparent")
        cards_frame.pack(side="left", fill="both", expand=True)

        modules = [
            ("📁", "CASE MANAGEMENT",  "Add, view, and manage criminal cases",        self._show_cases),
            ("👤", "PERSONNEL",        "Register detectives and forensic experts",     self._show_personnel),
            ("🔍", "SUSPECT TRACKING", "Track and update suspect records",             self._show_suspects),
            ("🔬", "EVIDENCE VAULT",   "Log and link physical & digital evidence",     self._show_evidence),
        ]

        row1 = ctk.CTkFrame(cards_frame, fg_color="transparent")
        row1.pack(fill="x", pady=4)
        row2 = ctk.CTkFrame(cards_frame, fg_color="transparent")
        row2.pack(fill="x", pady=4)

        for i, (icon, title, desc, cmd) in enumerate(modules):
            parent = row1 if i < 2 else row2
            card = ctk.CTkFrame(parent, fg_color=BG_CARD, corner_radius=10, cursor="hand2")
            card.pack(side="left", expand=True, fill="both", padx=4)

            inner = ctk.CTkFrame(card, fg_color="transparent")
            inner.pack(fill="both", expand=True, padx=14, pady=14)

            ico_lbl = ctk.CTkLabel(inner, text=icon, font=("Arial", 28))
            ico_lbl.pack(anchor="w")
            ctk.CTkLabel(inner, text=title, font=("Arial Black", 13, "bold"), text_color=WHITE).pack(anchor="w", pady=(4,2))
            ctk.CTkLabel(inner, text=desc, font=("Arial", 10), text_color=GRAY, wraplength=200, justify="left").pack(anchor="w")

            view_row = ctk.CTkFrame(inner, fg_color="transparent")
            view_row.pack(anchor="w", pady=(10, 0))
            ctk.CTkLabel(view_row, text="View Details  →", font=("Arial", 10), text_color=RED).pack(side="left")

            ctk.CTkFrame(card, fg_color=RED, height=3, corner_radius=0).pack(side="bottom", fill="x")

            card.bind("<Button-1>", lambda e, c=cmd: c())
            for child in card.winfo_children():
                child.bind("<Button-1>", lambda e, c=cmd: c())


        act_frame = ctk.CTkFrame(mid, fg_color=BG_CARD, corner_radius=10, width=280)
        act_frame.pack(side="right", fill="y", padx=(10, 0))
        act_frame.pack_propagate(False)

        act_hdr = ctk.CTkFrame(act_frame, fg_color="transparent")
        act_hdr.pack(fill="x", padx=14, pady=(14, 8))
        ctk.CTkLabel(act_hdr, text="⏱  RECENT ACTIVITY", font=("Arial Black", 12, "bold"), text_color=WHITE).pack(anchor="w")
        ctk.CTkFrame(act_frame, fg_color=DARK_GRAY, height=1).pack(fill="x", padx=14)

        act_scroll = ctk.CTkScrollableFrame(act_frame, fg_color="transparent", height=240)
        act_scroll.pack(fill="both", expand=True, padx=8)

        activity = self.sys.get_activity()
        color_map = {"yellow": YELLOW, "green": GREEN, "red": RED, "blue": BLUE, "purple": PURPLE}

        if not activity:
            ctk.CTkLabel(act_scroll, text="No activity yet.", font=("Arial", 10), text_color=GRAY).pack(pady=20)
        for item in activity:
            row = ctk.CTkFrame(act_scroll, fg_color="transparent")
            row.pack(fill="x", pady=3)
            dot_color = color_map.get(item.get("color", "green"), GREEN)
            ctk.CTkLabel(row, text="●", font=("Arial", 10), text_color=dot_color, width=16).pack(side="left")
            info = ctk.CTkFrame(row, fg_color="transparent")
            info.pack(side="left", fill="x", expand=True, padx=4)
            ctk.CTkLabel(info, text=item["msg"], font=("Arial", 10), text_color=WHITE, wraplength=180, justify="left").pack(anchor="w")
            ctk.CTkLabel(info, text=item["time"], font=("Arial", 9), text_color=GRAY).pack(anchor="w")

        ctk.CTkFrame(act_frame, fg_color=DARK_GRAY, height=1).pack(fill="x", padx=14)
        ctk.CTkButton(act_frame, text="↗  VIEW ALL ACTIVITY", fg_color="transparent", text_color=RED, font=("Arial", 10, "bold"), height=32, hover_color=BG_CARD2).pack(pady=8)

        qa_frame = ctk.CTkFrame(scroll, fg_color=BG_CARD, corner_radius=10)
        qa_frame.pack(fill="x", padx=20, pady=10)

        qa_inner = ctk.CTkFrame(qa_frame, fg_color="transparent")
        qa_inner.pack(fill="x", padx=14, pady=10)
        ctk.CTkLabel(qa_inner, text="⚡  QUICK ACTIONS", font=("Arial Black", 12, "bold"), text_color=WHITE).pack(side="left")

        qa_btns = ctk.CTkFrame(qa_frame, fg_color="transparent")
        qa_btns.pack(fill="x", padx=14, pady=(0, 10))

        quick_actions = [
            ("+ New Case",     RED,          self._show_cases),
            ("+ Add Suspect",  BG_CARD2,     self._show_suspects),
            ("+ Add Evidence", BG_CARD2,     self._show_evidence),
            ("+ Add Personnel",BG_CARD2,     self._show_personnel),
        ]
        for text, color, cmd in quick_actions:
            ctk.CTkButton(qa_btns, text=text, fg_color=color, hover_color=RED_HOVER, font=("Arial", 11, "bold"), height=36, corner_radius=6, command=cmd).pack(side="left", padx=4)


    def _show_cases(self):
        self._clear_content()
        self._set_active_nav("CASES")
        self._make_header("CASE MANAGEMENT", "Add, view, and manage criminal cases")

        tab_frame = ctk.CTkFrame(self.content, fg_color=BG_DARK, height=48, corner_radius=0)
        tab_frame.pack(fill="x")
        tab_frame.pack_propagate(False)

        self._case_panel_frame = ctk.CTkFrame(self.content, fg_color="transparent", corner_radius=0)
        self._case_panel_frame.pack(fill="both", expand=True)

        tabs = [("ALL CASES", self._case_list_panel),
                ("ADD CASE",  self._case_add_panel),
                ("REPORT",    self._case_report_panel),
                ("ASSIGN DET",self._case_assign_panel),
                ("LINK SUSP", self._case_link_suspect_panel),
                ("LINK EVID", self._case_link_evidence_panel)]

        self._case_tab_btns = {}
        for label, cmd in tabs:
            btn = ctk.CTkButton(tab_frame, text=label, fg_color="transparent", hover_color=RED_DARK, text_color=GRAY, font=("Arial", 11, "bold"), height=48, corner_radius=0, width=110, command=lambda c=cmd, l=label: self._switch_case_tab(l, c))
            btn.pack(side="left")
            self._case_tab_btns[label] = btn

        self._switch_case_tab("ALL CASES", self._case_list_panel)

    def _switch_case_tab(self, active, cmd):
        for name, btn in self._case_tab_btns.items():
            if name == active:
                btn.configure(fg_color=RED, text_color=WHITE)
            else:
                btn.configure(fg_color="transparent", text_color=GRAY)
                
        for w in self._case_panel_frame.winfo_children():
            w.destroy()
            
        load_frame = ctk.CTkFrame(self._case_panel_frame, fg_color="transparent")
        load_frame.pack(fill="both", expand=True)
        
        ctk.CTkLabel(load_frame, text=f"Querying backend for {active}...", font=("Arial", 12, "italic"), text_color=GRAY).pack(pady=(100, 10))
        
        progress = ctk.CTkProgressBar(load_frame, width=300, fg_color=BG_CARD, progress_color=RED)
        progress.pack()
        progress.set(0)
        
        def fill_bar(val):
            if val <= 1.0:
                progress.set(val)
                self.after(15, lambda: fill_bar(val + 0.1))
            else:
                load_frame.destroy()
                cmd() 
                
        fill_bar(0)

    def _case_list_panel(self):
        frame = ctk.CTkScrollableFrame(self._case_panel_frame, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        if not self.sys.cases:
            ctk.CTkLabel(frame, text="No cases registered yet. Click ADD CASE to create one.", font=("Arial", 13), text_color=GRAY).pack(pady=40)
            return

        hdr = ctk.CTkFrame(frame, fg_color=BG_DARK, corner_radius=6, height=36)
        hdr.pack(fill="x", pady=(0, 4))
        hdr.pack_propagate(False)
        for col, w in [("ID", 50), ("TITLE", 250), ("CRIME TYPE", 200), ("DATE", 120), ("STATUS", 150)]:
            ctk.CTkLabel(hdr, text=col, font=("Arial", 10, "bold"), text_color=GRAY, width=w, anchor="w").pack(side="left", padx=8)

        for case in self.sys.cases:
            row = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=6, height=44, cursor="hand2")
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)

            selected = (self._selected_case_id == case.get_id())
            if selected:
                row.configure(fg_color="#2a1a1a")

            for val, w in [(str(case.get_id()), 50), (case.get_title(), 250), (case.get_crime_type(), 200), (case.get_date(), 120)]:
                ctk.CTkLabel(row, text=val, font=("Arial", 11), text_color=WHITE, width=w, anchor="w").pack(side="left", padx=8)

            status = case.get_status()
            sc = GREEN if "closed" in status.lower() else YELLOW if "investigation" in status.lower() else GRAY
            ctk.CTkLabel(row, text=f"● {status}", font=("Arial", 10), text_color=sc, width=150, anchor="w").pack(side="left", padx=8)

            row.bind("<Button-1>", lambda e, cid=case.get_id(): self._select_case(cid))
            for child in row.winfo_children():
                child.bind("<Button-1>", lambda e, cid=case.get_id(): self._select_case(cid))
                
            normal_color = "#2a1a1a" if selected else BG_CARD
            self.bind_hover(row, normal_color, BG_CARD2)

        ctk.CTkLabel(frame, text="Click a row to select it for Report / Assign / Link operations.", font=("Arial", 9), text_color=DARK_GRAY).pack(anchor="w", pady=8)

    def _select_case(self, case_id):
        self._selected_case_id = case_id
        self._switch_case_tab("ALL CASES", self._case_list_panel)

    def _case_add_panel(self):
        frame = ctk.CTkFrame(self._case_panel_frame, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=30, pady=20)

        ctk.CTkLabel(frame, text="Register New Case", font=("Arial Black", 16, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 16))

        fields = {}

        def make_field(label, placeholder):
            row = ctk.CTkFrame(frame, fg_color="transparent")
            row.pack(fill="x", pady=6)
            ctk.CTkLabel(row, text=label, font=("Arial", 11, "bold"), text_color=GRAY, width=150, anchor="w").pack(side="left")
            entry = ctk.CTkEntry(row, placeholder_text=placeholder, font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=400)
            entry.pack(side="left", padx=8)
            return entry

        fields["title"]      = make_field("Case Title",  "e.g. Stolen Harry Potter book")
        fields["crime_type"] = make_field("Crime Type",  "e.g. Theft, Robbery, Fraud")
        fields["date"]       = make_field("Date",        "DD/MM/YYYY")
        fields["status"]     = make_field("Status",      "Open / Under Investigation / Closed")

        msg_label = ctk.CTkLabel(frame, text="", font=("Arial", 11), text_color=GREEN)
        msg_label.pack(anchor="w", pady=4)

        def submit():
            t = fields["title"].get().strip()
            ct = fields["crime_type"].get().strip()
            d = fields["date"].get().strip()
            s = fields["status"].get().strip()
            if not all([t, ct, d, s]):
                msg_label.configure(text="⚠ Please fill in all fields!", text_color=RED)
                return
            self.sys.add_case(t, ct, d, s)
            msg_label.configure(text="")
            self.show_toast(f"✓ Case '{t}' added successfully!")
            for f in fields.values():
                f.delete(0, "end")

        btn_row = ctk.CTkFrame(frame, fg_color="transparent")
        btn_row.pack(anchor="w", pady=16)
        ctk.CTkButton(btn_row, text="+ ADD CASE", fg_color=RED, hover_color=RED_HOVER, font=("Arial", 12, "bold"), height=40, width=160, command=submit).pack(side="left", padx=(0, 8))
        ctk.CTkButton(btn_row, text="CLEAR", fg_color=BG_CARD, hover_color=BG_CARD2, font=("Arial", 12), height=40, width=100, command=lambda: [f.delete(0, "end") for f in fields.values()]).pack(side="left")


    def _case_report_panel(self):
        frame = ctk.CTkScrollableFrame(self._case_panel_frame, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        if self._selected_case_id is None:
            ctk.CTkLabel(frame, text="⚠ Go to ALL CASES and click a case row to select it first.", font=("Arial", 13), text_color=GRAY).pack(pady=40)
            return

        case = self.sys.find_case(self._selected_case_id)
        if not case:
            ctk.CTkLabel(frame, text="Case not found.", font=("Arial", 13), text_color=RED).pack(pady=40)
            return

        ctk.CTkLabel(frame, text=f"Case Report — #{case.get_id()}: {case.get_title()}", font=("Arial Black", 16, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 12))

        def info_row(label, value, color=WHITE):
            row = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=6, height=40)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            ctk.CTkLabel(row, text=label, font=("Arial", 11, "bold"), text_color=GRAY, width=180, anchor="w").pack(side="left", padx=14)
            ctk.CTkLabel(row, text=value, font=("Arial", 11), text_color=color, anchor="w").pack(side="left")

        info_row("Case ID",    str(case.get_id()))
        info_row("Title",      case.get_title())
        info_row("Crime Type", case.get_crime_type())
        info_row("Date",       case.get_date())
        sc = GREEN if "closed" in case.get_status().lower() else YELLOW
        info_row("Status",     case.get_status(), sc)

        det = case.get_detective()
        info_row("Detective",  det.get_name() if det else "Not assigned", GREEN if det else GRAY)

        ctk.CTkLabel(frame, text=f"Suspects ({len(case.get_suspects())})", font=("Arial Black", 13, "bold"), text_color=WHITE).pack(anchor="w", pady=(16, 4))
        if not case.get_suspects():
            ctk.CTkLabel(frame, text="No suspects linked.", font=("Arial", 11), text_color=GRAY).pack(anchor="w", padx=14)
        for s in case.get_suspects():
            ctk.CTkLabel(frame, text=f"  • {s.get_name()} — {s.get_status()}", font=("Arial", 11), text_color=WHITE).pack(anchor="w", padx=14)

        ctk.CTkLabel(frame, text=f"Evidence ({len(case.get_evidences())})", font=("Arial Black", 13, "bold"), text_color=WHITE).pack(anchor="w", pady=(16, 4))
        if not case.get_evidences():
            ctk.CTkLabel(frame, text="No evidence linked.", font=("Arial", 11), text_color=GRAY).pack(anchor="w", padx=14)
        for e in case.get_evidences():
            ctk.CTkLabel(frame, text=f"  • {e.get_type()} — {e.get_location()}", font=("Arial", 11), text_color=WHITE).pack(anchor="w", padx=14)

        ctk.CTkFrame(frame, fg_color=DARK_GRAY, height=1).pack(fill="x", pady=16)
        ctk.CTkLabel(frame, text="Update Status", font=("Arial Black", 13, "bold"), text_color=WHITE).pack(anchor="w")

        status_entry = ctk.CTkEntry(frame, placeholder_text="New status...", font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=300)
        status_entry.pack(anchor="w", pady=8)
        msg = ctk.CTkLabel(frame, text="", font=("Arial", 11))
        msg.pack(anchor="w")

        def update_status():
            ns = status_entry.get().strip()
            if not ns:
                msg.configure(text="⚠ Enter a status!", text_color=RED)
                return
            self.sys.update_case_status(self._selected_case_id, ns)
            msg.configure(text="✓ Status updated!", text_color=GREEN)

        ctk.CTkButton(frame, text="UPDATE STATUS", fg_color=BLUE, hover_color="#1565c0", font=("Arial", 11, "bold"), height=36, width=160, command=update_status).pack(anchor="w", pady=4)


    def _case_assign_panel(self):
        frame = ctk.CTkFrame(self._case_panel_frame, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        if self._selected_case_id is None:
            ctk.CTkLabel(frame, text="⚠ Select a case from ALL CASES first.", font=("Arial", 13), text_color=GRAY).pack(pady=40)
            return

        ctk.CTkLabel(frame, text=f"Assign Detective to Case #{self._selected_case_id}", font=("Arial Black", 14, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 12))

        if not self.sys.detectives:
            ctk.CTkLabel(frame, text="No detectives registered. Go to PERSONNEL to add one.", font=("Arial", 12), text_color=GRAY).pack(pady=20)
            return

        scroll = ctk.CTkScrollableFrame(frame, fg_color="transparent", height=250)
        scroll.pack(fill="x")

        for d in self.sys.detectives:
            row = ctk.CTkFrame(scroll, fg_color=BG_CARD, corner_radius=6, height=44)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            ctk.CTkLabel(row, text=f"ID: {d.get_id()} | {d.get_name()} | {d.get_rank()} | Cases: {d.get_cases_solved()}", font=("Arial", 11), text_color=WHITE).pack(side="left", padx=14)

        ctk.CTkFrame(frame, fg_color=DARK_GRAY, height=1).pack(fill="x", pady=12)

        id_entry = ctk.CTkEntry(frame, placeholder_text="Enter Detective ID", font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=200)
        id_entry.pack(anchor="w", pady=4)
        msg = ctk.CTkLabel(frame, text="", font=("Arial", 11))
        msg.pack(anchor="w")

        def assign():
            try:
                did = int(id_entry.get().strip())
                if self.sys.assign_detective(self._selected_case_id, did):
                    msg.configure(text="✓ Detective assigned!", text_color=GREEN)
                else:
                    msg.configure(text="⚠ Detective not found!", text_color=RED)
            except ValueError:
                msg.configure(text="⚠ Enter a valid ID!", text_color=RED)

        ctk.CTkButton(frame, text="ASSIGN", fg_color=GREEN, hover_color="#1e7e34", font=("Arial", 11, "bold"), height=36, width=120, command=assign).pack(anchor="w", pady=4)

    def _case_link_suspect_panel(self):
        frame = ctk.CTkFrame(self._case_panel_frame, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        if self._selected_case_id is None:
            ctk.CTkLabel(frame, text="⚠ Select a case from ALL CASES first.", font=("Arial", 13), text_color=GRAY).pack(pady=40)
            return

        ctk.CTkLabel(frame, text=f"Link Suspect to Case #{self._selected_case_id}", font=("Arial Black", 14, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 12))

        if not self.sys.suspects:
            ctk.CTkLabel(frame, text="No suspects on record. Go to SUSPECTS to add one.", font=("Arial", 12), text_color=GRAY).pack(pady=20)
            return

        scroll = ctk.CTkScrollableFrame(frame, fg_color="transparent", height=200)
        scroll.pack(fill="x")
        for s in self.sys.suspects:
            row = ctk.CTkFrame(scroll, fg_color=BG_CARD, corner_radius=6, height=40)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            ctk.CTkLabel(row, text=f"ID: {s.get_id()} | {s.get_name()} | {s.get_status()}", font=("Arial", 11), text_color=WHITE).pack(side="left", padx=14)

        ctk.CTkFrame(frame, fg_color=DARK_GRAY, height=1).pack(fill="x", pady=12)
        id_entry = ctk.CTkEntry(frame, placeholder_text="Enter Suspect ID", font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=200)
        id_entry.pack(anchor="w", pady=4)
        msg = ctk.CTkLabel(frame, text="", font=("Arial", 11))
        msg.pack(anchor="w")

        def link():
            try:
                sid = int(id_entry.get().strip())
                if self.sys.link_suspect(self._selected_case_id, sid):
                    msg.configure(text="✓ Suspect linked!", text_color=GREEN)
                else:
                    msg.configure(text="⚠ Suspect not found!", text_color=RED)
            except ValueError:
                msg.configure(text="⚠ Enter a valid ID!", text_color=RED)

        ctk.CTkButton(frame, text="LINK", fg_color=GREEN, hover_color="#1e7e34", font=("Arial", 11, "bold"), height=36, width=120, command=link).pack(anchor="w", pady=4)

    def _case_link_evidence_panel(self):
        frame = ctk.CTkFrame(self._case_panel_frame, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        if self._selected_case_id is None:
            ctk.CTkLabel(frame, text="⚠ Select a case from ALL CASES first.", font=("Arial", 13), text_color=GRAY).pack(pady=40)
            return

        ctk.CTkLabel(frame, text=f"Link Evidence to Case #{self._selected_case_id}", font=("Arial Black", 14, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 12))

        if not self.sys.evidences:
            ctk.CTkLabel(frame, text="No evidence recorded. Go to EVIDENCE to add some.", font=("Arial", 12), text_color=GRAY).pack(pady=20)
            return

        scroll = ctk.CTkScrollableFrame(frame, fg_color="transparent", height=200)
        scroll.pack(fill="x")
        for e in self.sys.evidences:
            row = ctk.CTkFrame(scroll, fg_color=BG_CARD, corner_radius=6, height=40)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            ctk.CTkLabel(row, text=f"ID: {e.get_id()} | {e.get_type()} | {e.get_location()}", font=("Arial", 11), text_color=WHITE).pack(side="left", padx=14)

        ctk.CTkFrame(frame, fg_color=DARK_GRAY, height=1).pack(fill="x", pady=12)
        id_entry = ctk.CTkEntry(frame, placeholder_text="Enter Evidence ID", font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=200)
        id_entry.pack(anchor="w", pady=4)
        msg = ctk.CTkLabel(frame, text="", font=("Arial", 11))
        msg.pack(anchor="w")

        def link():
            try:
                eid = int(id_entry.get().strip())
                if self.sys.link_evidence(self._selected_case_id, eid):
                    msg.configure(text="✓ Evidence linked!", text_color=GREEN)
                else:
                    msg.configure(text="⚠ Evidence not found!", text_color=RED)
            except ValueError:
                msg.configure(text="⚠ Enter a valid ID!", text_color=RED)

        ctk.CTkButton(frame, text="LINK", fg_color=GREEN, hover_color="#1e7e34", font=("Arial", 11, "bold"), height=36, width=120, command=link).pack(anchor="w", pady=4)


    def _show_personnel(self):
        self._clear_content()
        self._set_active_nav("PERSONNEL")
        self._make_header("PERSONNEL MANAGEMENT", "Register detectives and forensic experts")

        tab_frame = ctk.CTkFrame(self.content, fg_color=BG_DARK, height=48, corner_radius=0)
        tab_frame.pack(fill="x")
        tab_frame.pack_propagate(False)

        self._pers_panel = ctk.CTkFrame(self.content, fg_color="transparent", corner_radius=0)
        self._pers_panel.pack(fill="both", expand=True)

        tabs = [("ALL PERSONNEL", self._personnel_list),
                ("ADD DETECTIVE", self._detective_add),
                ("ADD EXPERT",    self._expert_add)]

        self._pers_tab_btns = {}
        for label, cmd in tabs:
            btn = ctk.CTkButton(tab_frame, text=label, fg_color="transparent", hover_color=RED_DARK, text_color=GRAY, font=("Arial", 11, "bold"), height=48, corner_radius=0, width=140, command=lambda c=cmd, l=label: self._switch_pers_tab(l, c))
            btn.pack(side="left")
            self._pers_tab_btns[label] = btn

        self._switch_pers_tab("ALL PERSONNEL", self._personnel_list)

    def _switch_pers_tab(self, active, cmd):
        for name, btn in self._pers_tab_btns.items():
            btn.configure(fg_color=RED if name == active else "transparent", text_color=WHITE if name == active else GRAY)
        for w in self._pers_panel.winfo_children():
            w.destroy()
        cmd()

    def _personnel_list(self):
        frame = ctk.CTkScrollableFrame(self._pers_panel, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        ctk.CTkLabel(frame, text="DETECTIVES", font=("Arial Black", 13, "bold"), text_color=WHITE).pack(anchor="w", pady=(0,6))

        if not self.sys.detectives:
            ctk.CTkLabel(frame, text="No detectives registered.", font=("Arial", 11), text_color=GRAY).pack(anchor="w", padx=14, pady=4)
        for d in self.sys.detectives:
            row = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=6, height=44)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            ctk.CTkLabel(row, text=f"ID: {d.get_id()}", font=("Arial", 11, "bold"), text_color=RED, width=50).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=d.get_name(), font=("Arial", 11, "bold"), text_color=WHITE, width=180).pack(side="left")
            ctk.CTkLabel(row, text=d.get_rank(), font=("Arial", 11), text_color=GRAY, width=160).pack(side="left")
            ctk.CTkLabel(row, text=f"Cases: {d.get_cases_solved()}", font=("Arial", 11), text_color=YELLOW, width=100).pack(side="left")
            ctk.CTkLabel(row, text=d.get_contact(), font=("Arial", 11), text_color=GRAY).pack(side="left")

        ctk.CTkFrame(frame, fg_color=DARK_GRAY, height=1).pack(fill="x", pady=14)
        ctk.CTkLabel(frame, text="FORENSIC EXPERTS", font=("Arial Black", 13, "bold"), text_color=WHITE).pack(anchor="w", pady=(0,6))

        if not self.sys.experts:
            ctk.CTkLabel(frame, text="No forensic experts registered.", font=("Arial", 11), text_color=GRAY).pack(anchor="w", padx=14, pady=4)
        for e in self.sys.experts:
            row = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=6, height=44)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            ctk.CTkLabel(row, text=f"ID: {e.get_id()}", font=("Arial", 11, "bold"), text_color=RED, width=50).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=e.get_name(), font=("Arial", 11, "bold"), text_color=WHITE, width=180).pack(side="left")
            ctk.CTkLabel(row, text=e.get_specialization(), font=("Arial", 11), text_color=PURPLE, width=200).pack(side="left")
            ctk.CTkLabel(row, text=e.get_contact(), font=("Arial", 11), text_color=GRAY).pack(side="left")


    def _detective_add(self):
        frame = ctk.CTkFrame(self._pers_panel, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=30, pady=20)

        ctk.CTkLabel(frame, text="Register New Detective", font=("Arial Black", 16, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 16))

        fields = {}

        def make_field(label, placeholder):
            row = ctk.CTkFrame(frame, fg_color="transparent")
            row.pack(fill="x", pady=6)
            ctk.CTkLabel(row, text=label, font=("Arial", 11, "bold"), text_color=GRAY, width=150, anchor="w").pack(side="left")
            entry = ctk.CTkEntry(row, placeholder_text=placeholder, font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=400)
            entry.pack(side="left", padx=8)
            return entry

        fields["name"]    = make_field("Full Name",    "e.g. John Smith")
        fields["contact"] = make_field("Contact",      "Phone or email")
        fields["rank"]    = make_field("Rank",         "e.g. Inspector, SI, DSP")
        fields["cases"]   = make_field("Cases Solved", "e.g. 12")

        msg = ctk.CTkLabel(frame, text="", font=("Arial", 11))
        msg.pack(anchor="w", pady=4)

        def submit():
            n = fields["name"].get().strip()
            c = fields["contact"].get().strip()
            r = fields["rank"].get().strip()
            cs = fields["cases"].get().strip()
            if not all([n, c, r, cs]):
                msg.configure(text="⚠ Fill all fields!", text_color=RED)
                return
            try:
                int(cs)
            except ValueError:
                msg.configure(text="⚠ Cases Solved must be a number!", text_color=RED)
                return
            self.sys.add_detective(n, c, r, cs)
            msg.configure(text=f"✓ Detective '{n}' added!", text_color=GREEN)
            for f in fields.values():
                f.delete(0, "end")

        btn_row = ctk.CTkFrame(frame, fg_color="transparent")
        btn_row.pack(anchor="w", pady=16)
        ctk.CTkButton(btn_row, text="+ ADD DETECTIVE", fg_color=RED, hover_color=RED_HOVER, font=("Arial", 12, "bold"), height=40, width=180, command=submit).pack(side="left", padx=(0, 8))
        ctk.CTkButton(btn_row, text="CLEAR", fg_color=BG_CARD, hover_color=BG_CARD2, font=("Arial", 12), height=40, width=100, command=lambda: [f.delete(0, "end") for f in fields.values()]).pack(side="left")

    def _expert_add(self):
        frame = ctk.CTkFrame(self._pers_panel, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=30, pady=20)

        ctk.CTkLabel(frame, text="Register Forensic Expert", font=("Arial Black", 16, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 16))

        fields = {}

        def make_field(label, placeholder):
            row = ctk.CTkFrame(frame, fg_color="transparent")
            row.pack(fill="x", pady=6)
            ctk.CTkLabel(row, text=label, font=("Arial", 11, "bold"), text_color=GRAY, width=150, anchor="w").pack(side="left")
            entry = ctk.CTkEntry(row, placeholder_text=placeholder, font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=400)
            entry.pack(side="left", padx=8)
            return entry

        fields["name"]  = make_field("Full Name",       "e.g. Dr. Alice Chen")
        fields["contact"] = make_field("Contact",       "Phone or email")
        fields["spec"]  = make_field("Specialization",  "e.g. DNA Analysis, Ballistics")

        msg = ctk.CTkLabel(frame, text="", font=("Arial", 11))
        msg.pack(anchor="w", pady=4)

        def submit():
            n = fields["name"].get().strip()
            c = fields["contact"].get().strip()
            s = fields["spec"].get().strip()
            if not all([n, c, s]):
                msg.configure(text="⚠ Fill all fields!", text_color=RED)
                return
            self.sys.add_expert(n, c, s)
            msg.configure(text=f"✓ Expert '{n}' added!", text_color=GREEN)
            for f in fields.values():
                f.delete(0, "end")

        btn_row = ctk.CTkFrame(frame, fg_color="transparent")
        btn_row.pack(anchor="w", pady=16)
        ctk.CTkButton(btn_row, text="+ ADD EXPERT", fg_color=RED, hover_color=RED_HOVER, font=("Arial", 12, "bold"), height=40, width=160, command=submit).pack(side="left", padx=(0, 8))
        ctk.CTkButton(btn_row, text="CLEAR", fg_color=BG_CARD, hover_color=BG_CARD2, font=("Arial", 12), height=40, width=100, command=lambda: [f.delete(0, "end") for f in fields.values()]).pack(side="left")


    def _show_suspects(self):
        self._clear_content()
        self._set_active_nav("SUSPECTS")
        self._make_header("SUSPECT MANAGEMENT", "Track and update suspect records")

        tab_frame = ctk.CTkFrame(self.content, fg_color=BG_DARK, height=48, corner_radius=0)
        tab_frame.pack(fill="x")
        tab_frame.pack_propagate(False)

        self._susp_panel = ctk.CTkFrame(self.content, fg_color="transparent", corner_radius=0)
        self._susp_panel.pack(fill="both", expand=True)

        tabs = [("ALL SUSPECTS",  self._suspect_list),
                ("ADD SUSPECT",   self._suspect_add),
                ("UPDATE STATUS", self._suspect_update)]

        self._susp_tab_btns = {}
        for label, cmd in tabs:
            btn = ctk.CTkButton(tab_frame, text=label, fg_color="transparent", hover_color=RED_DARK, text_color=GRAY, font=("Arial", 11, "bold"), height=48, corner_radius=0, width=140, command=lambda c=cmd, l=label: self._switch_susp_tab(l, c))
            btn.pack(side="left")
            self._susp_tab_btns[label] = btn

        self._switch_susp_tab("ALL SUSPECTS", self._suspect_list)

    def _switch_susp_tab(self, active, cmd):
        for name, btn in self._susp_tab_btns.items():
            btn.configure(fg_color=RED if name == active else "transparent", text_color=WHITE if name == active else GRAY)
        for w in self._susp_panel.winfo_children():
            w.destroy()
        cmd()

    def _suspect_list(self):
        frame = ctk.CTkScrollableFrame(self._susp_panel, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        if not self.sys.suspects:
            ctk.CTkLabel(frame, text="No suspects on record. Click ADD SUSPECT.", font=("Arial", 13), text_color=GRAY).pack(pady=40)
            return

        hdr = ctk.CTkFrame(frame, fg_color=BG_DARK, corner_radius=6, height=36)
        hdr.pack(fill="x", pady=(0, 4))
        hdr.pack_propagate(False)
        for col, w in [("ID", 50), ("NAME", 200), ("STATUS", 180), ("DESCRIPTION", 350)]:
            ctk.CTkLabel(hdr, text=col, font=("Arial", 10, "bold"), text_color=GRAY, width=w, anchor="w").pack(side="left", padx=8)

        for s in self.sys.suspects:
            row = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=6, height=44)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            ctk.CTkLabel(row, text=str(s.get_id()), font=("Arial", 11, "bold"), text_color=RED, width=50, anchor="w").pack(side="left", padx=8)
            ctk.CTkLabel(row, text=s.get_name(), font=("Arial", 11, "bold"), text_color=WHITE, width=200, anchor="w").pack(side="left")
            status = s.get_status()
            sc = RED if "arrested" in status.lower() else GREEN if "cleared" in status.lower() else YELLOW
            ctk.CTkLabel(row, text=f"● {status}", font=("Arial", 10), text_color=sc, width=180, anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=s.get_description(), font=("Arial", 10), text_color=GRAY, width=350, anchor="w").pack(side="left")

    def _suspect_add(self):
        frame = ctk.CTkFrame(self._susp_panel, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=30, pady=20)

        ctk.CTkLabel(frame, text="Add New Suspect", font=("Arial Black", 16, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 16))

        fields = {}

        def make_field(label, placeholder):
            row = ctk.CTkFrame(frame, fg_color="transparent")
            row.pack(fill="x", pady=6)
            ctk.CTkLabel(row, text=label, font=("Arial", 11, "bold"), text_color=GRAY, width=150, anchor="w").pack(side="left")
            entry = ctk.CTkEntry(row, placeholder_text=placeholder, font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=400)
            entry.pack(side="left", padx=8)
            return entry

        fields["name"] = make_field("Suspect Name",  "Full name")
        fields["desc"] = make_field("Description",   "Physical description or background")
        fields["status"] = make_field("Status",      "Under Investigation / Arrested / Cleared")

        msg = ctk.CTkLabel(frame, text="", font=("Arial", 11))
        msg.pack(anchor="w", pady=4)

        def submit():
            n = fields["name"].get().strip()
            d = fields["desc"].get().strip()
            s = fields["status"].get().strip()
            if not all([n, d, s]):
                msg.configure(text="⚠ Fill all fields!", text_color=RED)
                return
            self.sys.add_suspect(n, d, s)
            msg.configure(text=f"✓ Suspect '{n}' added!", text_color=GREEN)
            for f in fields.values():
                f.delete(0, "end")

        btn_row = ctk.CTkFrame(frame, fg_color="transparent")
        btn_row.pack(anchor="w", pady=16)
        ctk.CTkButton(btn_row, text="+ ADD SUSPECT", fg_color=RED, hover_color=RED_HOVER, font=("Arial", 12, "bold"), height=40, width=180, command=submit).pack(side="left", padx=(0, 8))
        ctk.CTkButton(btn_row, text="CLEAR", fg_color=BG_CARD, hover_color=BG_CARD2, font=("Arial", 12), height=40, width=100, command=lambda: [f.delete(0, "end") for f in fields.values()]).pack(side="left")


    def _suspect_update(self):
        frame = ctk.CTkFrame(self._susp_panel, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=30, pady=20)

        ctk.CTkLabel(frame, text="Update Suspect Status", font=("Arial Black", 16, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 16))

        row1 = ctk.CTkFrame(frame, fg_color="transparent")
        row1.pack(fill="x", pady=6)
        ctk.CTkLabel(row1, text="Suspect ID", font=("Arial", 11, "bold"), text_color=GRAY, width=150, anchor="w").pack(side="left")
        id_entry = ctk.CTkEntry(row1, placeholder_text="e.g. 1", font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=200)
        id_entry.pack(side="left", padx=8)

        row2 = ctk.CTkFrame(frame, fg_color="transparent")
        row2.pack(fill="x", pady=6)
        ctk.CTkLabel(row2, text="New Status", font=("Arial", 11, "bold"), text_color=GRAY, width=150, anchor="w").pack(side="left")
        status_entry = ctk.CTkEntry(row2, placeholder_text="Arrested / Cleared / Under Investigation", font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=400)
        status_entry.pack(side="left", padx=8)

        msg = ctk.CTkLabel(frame, text="", font=("Arial", 11))
        msg.pack(anchor="w", pady=4)

        def update():
            try:
                sid = int(id_entry.get().strip())
                ns = status_entry.get().strip()
                if not ns:
                    msg.configure(text="⚠ Enter a status!", text_color=RED)
                    return
                if self.sys.update_suspect_status(sid, ns):
                    msg.configure(text="✓ Status updated!", text_color=GREEN)
                else:
                    msg.configure(text="⚠ Suspect not found!", text_color=RED)
            except ValueError:
                msg.configure(text="⚠ Enter a valid ID!", text_color=RED)

        ctk.CTkButton(frame, text="UPDATE STATUS", fg_color=BLUE, hover_color="#1565c0", font=("Arial", 11, "bold"), height=40, width=160, command=update).pack(anchor="w", pady=8)


    def _show_evidence(self):
        self._clear_content()
        self._set_active_nav("EVIDENCE")
        self._make_header("EVIDENCE VAULT", "Log and link physical & digital evidence")

        tab_frame = ctk.CTkFrame(self.content, fg_color=BG_DARK, height=48, corner_radius=0)
        tab_frame.pack(fill="x")
        tab_frame.pack_propagate(False)

        self._evid_panel = ctk.CTkFrame(self.content, fg_color="transparent", corner_radius=0)
        self._evid_panel.pack(fill="both", expand=True)

        tabs = [("ALL EVIDENCE", self._evidence_list),
                ("ADD EVIDENCE", self._evidence_add)]

        self._evid_tab_btns = {}
        for label, cmd in tabs:
            btn = ctk.CTkButton(tab_frame, text=label, fg_color="transparent", hover_color=RED_DARK, text_color=GRAY, font=("Arial", 11, "bold"), height=48, corner_radius=0, width=140, command=lambda c=cmd, l=label: self._switch_evid_tab(l, c))
            btn.pack(side="left")
            self._evid_tab_btns[label] = btn

        self._switch_evid_tab("ALL EVIDENCE", self._evidence_list)

    def _switch_evid_tab(self, active, cmd):
        for name, btn in self._evid_tab_btns.items():
            btn.configure(fg_color=RED if name == active else "transparent", text_color=WHITE if name == active else GRAY)
        for w in self._evid_panel.winfo_children():
            w.destroy()
        cmd()

    def _evidence_list(self):
        frame = ctk.CTkScrollableFrame(self._evid_panel, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        if not self.sys.evidences:
            ctk.CTkLabel(frame, text="No evidence recorded. Click ADD EVIDENCE.", font=("Arial", 13), text_color=GRAY).pack(pady=40)
            return

        hdr = ctk.CTkFrame(frame, fg_color=BG_DARK, corner_radius=6, height=36)
        hdr.pack(fill="x", pady=(0, 4))
        hdr.pack_propagate(False)
        for col, w in [("ID", 50), ("TYPE", 200), ("LOCATION", 250), ("DETAILS", 350)]:
            ctk.CTkLabel(hdr, text=col, font=("Arial", 10, "bold"), text_color=GRAY, width=w, anchor="w").pack(side="left", padx=8)

        for e in self.sys.evidences:
            row = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=6, height=44)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            ctk.CTkLabel(row, text=str(e.get_id()), font=("Arial", 11, "bold"), text_color=RED, width=50, anchor="w").pack(side="left", padx=8)
            ctk.CTkLabel(row, text=e.get_type(), font=("Arial", 11, "bold"), text_color=WHITE, width=200, anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=e.get_location(), font=("Arial", 11), text_color=GRAY, width=250, anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=e.get_details(), font=("Arial", 10), text_color=GRAY, width=350, anchor="w").pack(side="left")

    def _evidence_add(self):
        frame = ctk.CTkFrame(self._evid_panel, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=30, pady=20)

        ctk.CTkLabel(frame, text="Log New Evidence", font=("Arial Black", 16, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 16))

        fields = {}

        def make_field(label, placeholder):
            row = ctk.CTkFrame(frame, fg_color="transparent")
            row.pack(fill="x", pady=6)
            ctk.CTkLabel(row, text=label, font=("Arial", 11, "bold"), text_color=GRAY, width=150, anchor="w").pack(side="left")
            entry = ctk.CTkEntry(row, placeholder_text=placeholder, font=("Arial", 12), fg_color=BG_CARD, border_color=DARK_GRAY, text_color=WHITE, height=38, width=400)
            entry.pack(side="left", padx=8)
            return entry

        fields["type"]     = make_field("Evidence Type",    "e.g. Fingerprint, Weapon, DNA")
        fields["details"]  = make_field("Details",          "Description of the evidence (e.g. dropped Harry Potter book)")
        fields["location"] = make_field("Location Found",   "Where was it found?")

        msg = ctk.CTkLabel(frame, text="", font=("Arial", 11))
        msg.pack(anchor="w", pady=4)

        def submit():
            t = fields["type"].get().strip()
            d = fields["details"].get().strip()
            l = fields["location"].get().strip()
            if not all([t, d, l]):
                msg.configure(text="⚠ Fill all fields!", text_color=RED)
                return
            self.sys.add_evidence(t, d, l)
            msg.configure(text=f"✓ Evidence '{t}' recorded!", text_color=GREEN)
            for f in fields.values():
                f.delete(0, "end")

        btn_row = ctk.CTkFrame(frame, fg_color="transparent")
        btn_row.pack(anchor="w", pady=16)
        ctk.CTkButton(btn_row, text="+ ADD EVIDENCE", fg_color=RED, hover_color=RED_HOVER, font=("Arial", 12, "bold"), height=40, width=180, command=submit).pack(side="left", padx=(0, 8))
        ctk.CTkButton(btn_row, text="CLEAR", fg_color=BG_CARD, hover_color=BG_CARD2, font=("Arial", 12), height=40, width=100, command=lambda: [f.delete(0, "end") for f in fields.values()]).pack(side="left")


    def _show_reports(self):
        self._clear_content()
        self._set_active_nav("REPORTS")
        self._make_header("REPORTS", "Summary and statistics")

        frame = ctk.CTkScrollableFrame(self.content, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(frame, text="System Summary", font=("Arial Black", 16, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 16))


        def stat_row(label, value, color=WHITE):
            row = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=6, height=44)
            row.pack(fill="x", pady=2)
            row.pack_propagate(False)
            self.bind_hover(row, BG_CARD, BG_CARD2)
            ctk.CTkLabel(row, text=label, font=("Arial", 12, "bold"), text_color=GRAY, width=250, anchor="w").pack(side="left", padx=14)
            
            val_lbl = AnimatedCounter(row, target_value=value, duration=800, font=("Arial Black", 14, "bold"), text_color=color)
            val_lbl.pack(side="left")


        stat_row("Total Cases",          self.sys.total_cases(),    YELLOW)
        stat_row("Open / Active Cases",  self.sys.open_cases(),     RED)
        stat_row("Closed Cases",         self.sys.closed_cases(),   GREEN)
        stat_row("Total Detectives",     len(self.sys.detectives),  BLUE)
        stat_row("Total Forensic Experts",len(self.sys.experts),    PURPLE)
        stat_row("Total Suspects",       self.sys.total_suspects(), RED)
        stat_row("Total Evidence Items", self.sys.total_evidence(), BLUE)


        ctk.CTkFrame(frame, fg_color=DARK_GRAY, height=1).pack(fill="x", pady=16)
        ctk.CTkLabel(frame, text="All Cases", font=("Arial Black", 14, "bold"), text_color=WHITE).pack(anchor="w", pady=(0, 8))

        if not self.sys.cases:
            ctk.CTkLabel(frame, text="No cases registered.", font=("Arial", 11), text_color=GRAY).pack(anchor="w")
        for c in self.sys.cases:
            row = ctk.CTkFrame(frame, fg_color=BG_CARD, corner_radius=6)
            row.pack(fill="x", pady=3, padx=2)
            top = ctk.CTkFrame(row, fg_color="transparent")
            top.pack(fill="x", padx=14, pady=8)
            ctk.CTkLabel(top, text=f"#{c.get_id()} — {c.get_title()}", font=("Arial", 12, "bold"), text_color=WHITE).pack(side="left")
            sc = GREEN if "closed" in c.get_status().lower() else YELLOW
            ctk.CTkLabel(top, text=f"● {c.get_status()}", font=("Arial", 10), text_color=sc).pack(side="right")
            bot = ctk.CTkFrame(row, fg_color="transparent")
            bot.pack(fill="x", padx=14, pady=(0, 8))
            ctk.CTkLabel(bot, text=f"Crime: {c.get_crime_type()}  |  Date: {c.get_date()}  |  Suspects: {len(c.get_suspects())}  |  Evidence: {len(c.get_evidences())}", font=("Arial", 10), text_color=GRAY).pack(side="left")


if __name__ == "__main__":
    app = EchoesOfCrimeApp()
    app.mainloop()