import importlib
import customtkinter as ctk
import ui_theme

# (Sidebar text, file name without .py, class name inside the file)
SCREENS = [
    ("Dashboard",       "dashboard",      "DashboardScreen"),
    ("Customers",       "customer",       "CustomerScreen"),
    ("Tariffs",         "tariff",         "TariffScreen"),
    ("Meters",          "meter",          "MeterScreen"),
    ("Meter Reading",   "reading",        "ReadingScreen"),
    ("Billing",         "billing",        "BillingScreen"),
    ("Payments",        "payment",        "PaymentScreen"),
    ("Billing History", "reports",        "HistoryScreen"),
    ("Reports",         "reports",        "ReportsScreen"),
]


class PlaceholderScreen(ctk.CTkFrame):
    """Shown when a member's screen is not finished or has an error."""

    def __init__(self, parent, app, screen_name, reason):
        super().__init__(parent, fg_color="transparent")
        ui_theme.make_title(self, screen_name, "This screen is not merged yet.")
        ui_theme.make_label(self, "Reason: " + reason).pack(
            anchor="w", padx=ui_theme.PAD * 2)


class KwattaApp(ctk.CTk):
    """The main window. Other screens can call self.app.show_screen("Billing")."""

    def __init__(self):
        super().__init__()
        self.title(ui_theme.APP_NAME + " – " + ui_theme.APP_SUBTITLE)
        self.geometry("1200x720")
        self.minsize(1000, 620)
        self.configure(fg_color=ui_theme.COLORS["bg"])

        # Column 0 = sidebar, column 1 = content area
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.screens = {}          # screen name -> screen object (made once)
        self.sidebar_buttons = {}  # screen name -> sidebar button
        self.current_screen = None

        self.build_sidebar()

        self.content = ctk.CTkFrame(self, fg_color=ui_theme.COLORS["bg"], corner_radius=0)
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(0, weight=1)

        self.show_screen("Dashboard")

    # -----------------------------------------------------------
    # Sidebar
    # -----------------------------------------------------------
    def build_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=220, corner_radius=0,
                               fg_color=ui_theme.COLORS["sidebar"])
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.grid_propagate(False)

        ctk.CTkLabel(sidebar, text="⚡ " + ui_theme.APP_NAME,
                     font=ui_theme.FONTS["logo"],
                     text_color=ui_theme.COLORS["primary"]).pack(pady=(24, 0))
        ctk.CTkLabel(sidebar, text=ui_theme.APP_TAGLINE,
                     font=ui_theme.FONTS["small"],
                     text_color=ui_theme.COLORS["muted"]).pack(pady=(0, 20))

        # One button per screen (loop instead of writing 9 buttons)
        for screen_name, file_name, class_name in SCREENS:
            button = ctk.CTkButton(
                sidebar, text=screen_name, anchor="w",
                height=ui_theme.BUTTON_HEIGHT, font=ui_theme.FONTS["label"],
                fg_color="transparent", hover_color=ui_theme.COLORS["card"],
                text_color=ui_theme.COLORS["text"],
                command=lambda name=screen_name: self.show_screen(name))
            button.pack(fill="x", padx=12, pady=2)
            self.sidebar_buttons[screen_name] = button

        # Disclaimer required by the PIT guide
        ctk.CTkLabel(sidebar, text=ui_theme.DISCLAIMER, wraplength=190,
                     justify="left", font=ui_theme.FONTS["small"],
                     text_color=ui_theme.COLORS["muted"]).pack(
            side="bottom", padx=12, pady=16)

    # -----------------------------------------------------------
    # Screen loading and switching
    # -----------------------------------------------------------
    def load_screen(self, screen_name):
        """Import the member's screen class and create it. Placeholder if it fails."""
        for name, file_name, class_name in SCREENS:
            if name == screen_name:
                try:
                    module = importlib.import_module(file_name)
                    screen_class = getattr(module, class_name)
                    return screen_class(self.content, self)
                except ModuleNotFoundError:
                    reason = file_name + ".py is not in the folder yet."
                except AttributeError:
                    reason = class_name + " is not in " + file_name + ".py yet."
                except Exception as error:
                    reason = "Error while opening the screen: " + str(error)
                return PlaceholderScreen(self.content, self, screen_name, reason)
        return PlaceholderScreen(self.content, self, screen_name, "Unknown screen.")

    def show_screen(self, screen_name):
        """Hide the current screen, show the chosen one and refresh it."""
        if screen_name not in self.screens:
            self.screens[screen_name] = self.load_screen(screen_name)

        if self.current_screen is not None:
            self.current_screen.grid_remove()

        screen = self.screens[screen_name]
        screen.grid(row=0, column=0, sticky="nsew")
        self.current_screen = screen

        if hasattr(screen, "refresh"):
            screen.refresh()

        # Highlight the active sidebar button
        for name, button in self.sidebar_buttons.items():
            if name == screen_name:
                button.configure(fg_color=ui_theme.COLORS["primary"], text_color="#111827")
            else:
                button.configure(fg_color="transparent", text_color=ui_theme.COLORS["text"])

    def refresh_all(self):
        """
        Call self.app.refresh_all() after adding a customer, saving a bill
        or recording a payment, so the dashboard and reports stay updated.
        """
        for screen in self.screens.values():
            if hasattr(screen, "refresh"):
                screen.refresh()


if __name__ == "__main__":
    ui_theme.apply_theme()
    app = KwattaApp()
    app.mainloop()
