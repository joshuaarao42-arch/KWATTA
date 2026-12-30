customers = []
meters = []
tariffs = []
readings = []
bills = []
payments = []

# ID generator
# The method that returns each kind of record's ID (see INTERFACE_SHEET.txt)
ID_GETTERS = {
    "KW": "get_account_id",
    "MTR": "get_meter_id",
    "TRF": "get_tariff_id",
    "BILL": "get_bill_id",
    "PAY": "get_payment_id",
}

def generate_id(prefix, records):
    """Return a new ID: one more than the highest number in use, so deleting a record is safe."""
    highest = len(records)
    for record in records:
        get_id = getattr(record, ID_GETTERS.get(prefix, ""), None)
        if get_id is None:
            continue
        number = int(get_id().split("-")[1])
        if number > highest:
            highest = number
    next_number = highest + 1
    return f"{prefix}-{next_number:04d}"

def find_customer(account_id):
    """Return the Customer with this account_id, or None if not found."""
    for customer in customers:
        if customer.get_account_id() == account_id:
            return customer
    return None


def find_meter(meter_id):
    """Return the Meter with this meter_id, or None if not found."""
    for meter in meters:
        if meter.get_meter_id() == meter_id:
            return meter
    return None


def find_meter_by_account(account_id):
    """Return the Meter assigned to this account, or None."""
    for meter in meters:
        if meter.get_account_id() == account_id:
            return meter
    return None


def find_bill(bill_id):
    """Return the bill with this bill_id, or None if not found."""
    for bill in bills:
        if bill.get_bill_id() == bill_id:
            return bill
    return None


def get_bills_for_account(account_id):
    """Return a list of all bills of one account (can be empty)."""
    result = []
    for bill in bills:
        if bill.get_account_id() == account_id:
            result.append(bill)
    return result


def get_payments_for_bill(bill_id):
    """Return a list of all payments made for one bill (can be empty)."""
    result = []
    for payment in payments:
        if payment.get_bill_id() == bill_id:
            result.append(payment)
    return result


def bill_exists(account_id, period):
    """True if this account already has a bill for this period (blocks duplicates)."""
    for bill in bills:
        if bill.get_account_id() == account_id and bill.get_period() == period:
            return True
    return False


def has_billing_history(account_id):
    """True if the customer has at least one bill (then deactivate, do not delete)."""
    return len(get_bills_for_account(account_id)) > 0
