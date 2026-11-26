KWATTA: A Multi-Classification Electricity Billing and Management System
CEPALCO Simulation | CS 112 - Computer Programming 1 | Final PIT
"Kada watt, may kwarta."

Academic simulation only - not an official utility billing system.
All customer records are fictional.

------------------------------------------------------------
REQUIREMENTS
------------------------------------------------------------
- Python 3.10 or newer
- CustomTkinter 5.2.2
  Thonny: Tools > Manage packages > search "customtkinter" > Install
  Command line: pip install customtkinter==5.2.2

------------------------------------------------------------
HOW TO RUN
------------------------------------------------------------
1. Keep all .py files in the same folder.
2. Open main.py in Thonny.
3. Press F5 (Run).

------------------------------------------------------------
FILES
------------------------------------------------------------
main.py            Main window, sidebar, screen switching     (Joshua)
ui_theme.py        Colors, fonts, tables, popups               (Joshua)
data_store.py      Shared lists and search helpers             (Joshua)
customer.py        Customer class + customer screen            (Cagata)
classification.py  Tariff classes + business types             (Cabatana)
tariff.py          Tariff class + tariff screen                (Amper)
meter.py           Meter class + meter screen                  (Adlaon)
reading.py         Meter readings + consumption                (Anghay)
billing.py         Billing class, charges, statement           (Aque, Buniel)
payment.py         Payment class + payment screen              (Ala)
reports.py         Billing history + reports                   (Bolo)
dashboard.py       Dashboard totals                            (AJ)
features.py        High-consumption alert, CSV export          (Anasco)

------------------------------------------------------------
NOTES
------------------------------------------------------------
- Data is stored in memory (lists) and resets when the app closes.
- Amounts are shown in PHP with 2 decimal places.
