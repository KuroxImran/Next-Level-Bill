import datetime
import random

# ================= MENU =================
menu = {
    'Pizza': 40,
    'Pasta': 50,
    'Burger': 60,
    'Salad': 70,
    'Coffee': 80
}

GST_RATE = 0.05  # 5% GST

# ================= WELCOME =================
print("\n🍴 Welcome to HUNGER HOTEL 🍴")
print("=" * 45)

print("\nMenu:")
for item, price in menu.items():
    print(f"{item:<10} : Rs {price}")
print("=" * 45)

# ================= ORDERING =================
order_items = []
subtotal = 0

while True:
    item = input("\nEnter item name (or 'done' to finish): ").title()

    if item == "Done":
        break

    if item in menu:
        try:
            qty = int(input(f"Enter quantity of {item}: "))
            if qty <= 0:
                print("⚠️ Quantity must be greater than 0")
                continue
        except ValueError:
            print("⚠️ Please enter a valid number")
            continue

        price = menu[item]
        cost = price * qty
        subtotal += cost
        order_items.append((item, qty, price, cost))

        print(f"✅ Added: {item} x {qty} = Rs {cost}")
    else:
        print("❌ Item not available")

# ================= BILL CALCULATION =================
if not order_items:
    print("\nNo items ordered. Thank you!")
    exit()

gst_amount = subtotal * GST_RATE

discount = 0
apply_discount = input("\nApply discount? (Yes/No): ").lower()
if apply_discount == "yes":
    try:
        discount = float(input("Enter discount amount (Rs): "))
        if discount < 0:
            discount = 0
    except ValueError:
        discount = 0

grand_total = subtotal + gst_amount - discount

# ================= PAYMENT =================
print("\nPayment Methods: Cash / UPI / Card")
payment_method = input("Choose payment method: ").title()

paid_amount = grand_total
change = 0

if payment_method == "Cash":
    while True:
        try:
            paid_amount = float(input("Enter cash paid: Rs "))
            if paid_amount < grand_total:
                print("⚠️ Insufficient cash!")
            else:
                change = paid_amount - grand_total
                break
        except ValueError:
            print("⚠️ Enter valid amount")

# ================= RECEIPT =================
invoice_no = random.randint(10000, 99999)
date_time = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

print("\n\n🧾 FINAL BILL")
print("=" * 45)
print("        HUNGER HOTEL")
print("   Delicious Food, Happy Mood")
print("=" * 45)
print(f"Invoice No : {invoice_no}")
print(f"Date       : {date_time}")
print("-" * 45)

print("Item       Qty   Price   Total")
print("-" * 45)
for item, qty, price, cost in order_items:
    print(f"{item:<10} {qty:<5} Rs{price:<6} Rs{cost}")

print("-" * 45)
print(f"Subtotal          : Rs {subtotal:.2f}")
print(f"GST (5%)          : Rs {gst_amount:.2f}")
print(f"Discount          : Rs {discount:.2f}")
print("-" * 45)
print(f"GRAND TOTAL       : Rs {grand_total:.2f}")
print(f"Payment Method    : {payment_method}")

if payment_method == "Cash":
    print(f"Cash Paid         : Rs {paid_amount:.2f}")
    print(f"Change Returned   : Rs {change:.2f}")

print("=" * 45)
print("🙏 Thank you! Visit Again 🙏")
print("=" * 45)

# ================= SAVE BILL =================
with open("bill.txt", "a") as file:
    file.write("\n\n====== HUNGER HOTEL BILL ======\n")
    file.write(f"Invoice No: {invoice_no}\n")
    file.write(f"Date: {date_time}\n")
    for item, qty, price, cost in order_items:
        file.write(f"{item} x {qty} = Rs {cost}\n")
    file.write(f"Subtotal: Rs {subtotal}\n")
    file.write(f"GST: Rs {gst_amount}\n")
    file.write(f"Discount: Rs {discount}\n")
    file.write(f"Grand Total: Rs {grand_total}\n")
    file.write(f"Payment Method: {payment_method}\n")
    file.write("===============================\n")
