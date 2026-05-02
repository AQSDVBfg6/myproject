# card_protection_helper.py

print("=== Card Protection Helper ===")

bank_name = input("Bank name: ")
bank_phone = input("Bank support phone: ")

print("\nDo these NOW if your card may be stolen:")
steps = [
    "1. Open your bank app and freeze/block the card.",
    "2. Turn on transaction notifications.",
    "3. Check recent transactions.",
    "4. Report any unknown payment to the bank.",
    "5. Request a new card if the CVV/card is exposed.",
    "6. Never share CVV, OTP, or card number with anyone."
]

for step in steps:
    print(step)

print("\nYour bank info:")
print("Bank:", bank_name)
print("Support phone:", bank_phone)

print("\nEmergency sentence:")
print("Hello, I want to block my card and report unauthorized transactions.")
