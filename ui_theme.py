import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk

# App text
APP_NAME = "KWATTA"
APP_TAGLINE = "Kada watt, may kwarta."
APP_SUBTITLE = "Multi-Classification Electricity Billing System (CEPALCO Simulation)"
DISCLAIMER = "Academic simulation only – not an official utility billing system"

# Colors (electric yellow on dark navy)
COLORS = {
    "bg": "#0F172A",          # main background
    "sidebar": "#111827",     # sidebar background
    "card": "#1E293B",        # cards / panels
    "primary": "#FACC15",     # KWATTA yellow (buttons, highlights)
    "primary_hover": "#EAB308",
    "text": "#F8FAFC",        # main text
    "muted": "#94A3B8",       # secondary text
    "success": "#22C55E",     # paid
    "warning": "#F59E0B",     # partial
    "danger": "#EF4444",      # unpaid / errors
    "row_alt": "#172033",     # every other table row
}

# Fonts (tuples so they work before and after the window exists)
FONT_FAMILY = "Segoe UI"
FONTS = {
    "logo": (FONT_FAMILY, 26, "bold"),
    "title": (FONT_FAMILY, 22, "bold"),
    "subtitle": (FONT_FAMILY, 13),
    "label": (FONT_FAMILY, 13),
    "label_bold": (FONT_FAMILY, 13, "bold"),
    "button": (FONT_FAMILY, 13, "bold"),
    "small": (FONT_FAMILY, 11),
    "big_number": (FONT_FAMILY, 24, "bold"),
}

# Sizes
BUTTON_HEIGHT = 36
ENTRY_WIDTH = 260
PAD = 12


def apply_theme():
    """Call once in main.py before creating the window."""
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")


# Number formatting (rounding rule: 2 decimal places, standard rounding)
def format_peso(amount):
    """1234.5 -> 'PHP 1,234.50'"""
    return f"PHP {amount:,.2f}"


def format_kwh(kwh):
    """200 -> '200.00 kWh'"""
    return f"{kwh:,.2f} kWh"

# Ready-made widgets
def make_title(parent, title, subtitle=""):
    """Page header at the top of every screen. Returns the frame."""
    frame = ctk.CTkFrame(parent, fg_color="transparent")
    frame.pack(fill="x", padx=PAD * 2, pady=(PAD * 2, PAD))

    ctk.CTkLabel(frame, text=title, font=FONTS["title"],
                 text_color=COLORS["text"]).pack(anchor="w")
    if subtitle != "":
        ctk.CTkLabel(frame, text=subtitle, font=FONTS["subtitle"],
                     text_color=COLORS["muted"]).pack(anchor="w")
    return frame


def make_button(parent, text, command, primary=True):
    """Standard KWATTA button. primary=False gives a gray button (Clear, Cancel)."""
    if primary:
        return ctk.CTkButton(parent, text=text, command=command,
                             height=BUTTON_HEIGHT, font=FONTS["button"],
                             fg_color=COLORS["primary"],
                             hover_color=COLORS["primary_hover"],
                             text_color="#111827")
    return ctk.CTkButton(parent, text=text, command=command,
                         height=BUTTON_HEIGHT, font=FONTS["button"],
                         fg_color=COLORS["card"], hover_color="#334155",
                         text_color=COLORS["text"])


def make_entry(parent, placeholder=""):
    """Standard text box."""
    return ctk.CTkEntry(parent, width=ENTRY_WIDTH, height=BUTTON_HEIGHT,
                        placeholder_text=placeholder, font=FONTS["label"])


def make_label(parent, text, bold=False):
    """Standard label."""
    font = FONTS["label_bold"] if bold else FONTS["label"]
    return ctk.CTkLabel(parent, text=text, font=font, text_color=COLORS["text"])


def make_card(parent, label_text, value_text="0"):
    """
    Stat card for the dashboard. Returns (card_frame, value_label).
    Change the number later with: value_label.configure(text="123")
    """
    card = ctk.CTkFrame(parent, fg_color=COLORS["card"], corner_radius=12)
    ctk.CTkLabel(card, text=label_text, font=FONTS["small"],
                 text_color=COLORS["muted"]).pack(anchor="w", padx=PAD, pady=(PAD, 0))
    value_label = ctk.CTkLabel(card, text=value_text, font=FONTS["big_number"],
                               text_color=COLORS["primary"])
    value_label.pack(anchor="w", padx=PAD, pady=(0, PAD))
    return card, value_label

# Table (CustomTkinter has no table, so we style ttk.Treeview)
_table_style_ready = False


def _setup_table_style():
    """Make ttk.Treeview match the dark KWATTA theme (runs only once)."""
    global _table_style_ready
    if _table_style_ready:
        return
    style = ttk.Style()
    style.theme_use("default")
    style.configure("Kwatta.Treeview",
                    background=COLORS["card"], foreground=COLORS["text"],
                    fieldbackground=COLORS["card"], rowheight=30,
                    font=FONTS["label"], borderwidth=0)
    style.configure("Kwatta.Treeview.Heading",
                    background=COLORS["sidebar"], foreground=COLORS["primary"],
                    font=FONTS["label_bold"], relief="flat")
    style.map("Kwatta.Treeview",
              background=[("selected", COLORS["primary"])],
              foreground=[("selected", "#111827")])
    _table_style_ready = True


def make_table(parent, columns, height=10):
    """
    Create a table with the given column names. Returns the Treeview.
        table = ui_theme.make_table(self, ["Bill ID", "Account", "Total"])
        ui_theme.fill_table(table, [["BILL-0001", "KW-0001", "PHP 2,120.00"]])
    Get the selected row with: ui_theme.get_selected_row(table)
    """
    _setup_table_style()

    frame = ctk.CTkFrame(parent, fg_color=COLORS["card"], corner_radius=12)
    frame.pack(fill="both", expand=True, padx=PAD * 2, pady=PAD)

    table = ttk.Treeview(frame, columns=columns, show="headings",
                         height=height, style="Kwatta.Treeview")
    for column in columns:
        table.heading(column, text=column)
        table.column(column, anchor="w", width=140)
    table.tag_configure("odd", background=COLORS["row_alt"])

    scrollbar = ctk.CTkScrollbar(frame, command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)

    table.pack(side="left", fill="both", expand=True, padx=(PAD, 0), pady=PAD)
    scrollbar.pack(side="right", fill="y", padx=(0, PAD // 2), pady=PAD)
    return table


def fill_table(table, rows):
    """Remove old rows, then insert new ones. rows = list of lists."""
    for item in table.get_children():
        table.delete(item)
    for index, row in enumerate(rows):
        tag = "odd" if index % 2 == 1 else ""
        table.insert("", "end", values=row, tags=(tag,))


def get_selected_row(table):
    """Return the values of the selected row as a list, or None if nothing is selected."""
    selected = table.selection()
    if len(selected) == 0:
        return None
    return list(table.item(selected[0], "values"))

# Popups (same look for every error and message)
def show_error(message, title="Error"):
    """Use for invalid input, duplicates, missing tariffs, etc."""
    messagebox.showerror(title, message)


def show_info(message, title="Success"):
    """Use after a successful save, bill or payment."""
    messagebox.showinfo(title, message)


def show_warning(message, title="Warning"):
    """Use for alerts like high consumption."""
    messagebox.showwarning(title, message)


def ask_yes_no(message, title="Confirm"):
    """Return True if the user clicks Yes."""
    return messagebox.askyesno(title, message)
