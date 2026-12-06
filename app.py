import json
import csv
import os
from datetime import datetime

# Automatically finds providers.json whether in same folder or inside Sahulat_Data_Pack
POSSIBLE_PATHS = [
    "providers.json",
    os.path.join("Sahulat_Data_Pack", "clean", "providers.json"),
    os.path.join("Sahulat_Data_Pack", "providers.json"),
]
ESTIMATES_CSV = "sahulat_estimates.csv"


def load_providers():
    """Load providers from JSON with error handling."""
    providers_path = next((p for p in POSSIBLE_PATHS if os.path.exists(p)), None)
    if not providers_path:
        print("\n[Error] 'providers.json' not found! Please place providers.json in this folder.")
        return []
    try:
        with open(providers_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"\n[Error] Failed to read file: {e}")
        return []


def calculate_late_fee(category, is_late):
    """Sahulat Policy: PKR 200 late fee for Home Services, 0 for Health/Education."""
    if not is_late:
        return 0
    return 200 if category.strip().lower() == "home services" else 0


def save_to_csv(record):
    """Save booking estimate to CSV file."""
    file_exists = os.path.exists(ESTIMATES_CSV)
    try:
        with open(ESTIMATES_CSV, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=record.keys())
            if not file_exists:
                writer.writeheader()
            writer.writerow(record)
        print("\n[Success] Estimate saved to 'sahulat_estimates.csv'!")
    except Exception as e:
        print(f"\n[Error] Could not save CSV: {e}")


def add_estimate(providers):
    area = input("\nEnter Area (e.g., DHA, Clifton, North Nazimabad, Malir): ").strip()
    service = input("Enter Service (e.g., Deep Cleaning, AC Repair, Plumber, GP Consultation): ").strip()

    matches = [
        p for p in providers
        if area.lower() in p.get("areas_served", "").lower()
        and service.lower() == p.get("service_name", "").lower()
    ]

    if not matches:
        print("\n[Warning] No providers found for this area and service.")
        return

    print(f"\n--- {len(matches)} Providers Found ---")
    for i, p in enumerate(matches, 1):
        v_tag = "Verified" if p["verified"] else "Unverified"
        print(f"{i}. {p['provider_name']} ({p['provider_id']}) | Rating: {p['rating_avg']} | {v_tag} | Range: PKR {p['min_price_pkr']} - {p['max_price_pkr']}")

    try:
        choice = int(input("\nSelect Provider Number (1, 2...): "))
        if choice < 1 or choice > len(matches):
            print("[Error] Invalid provider number!")
            return
        selected = matches[choice - 1]

        quoted = float(input(f"Enter Quoted Price (PKR {selected['min_price_pkr']} - {selected['max_price_pkr']}): "))
        if quoted <= 0:
            print("[Error] Price must be greater than PKR 0!")
            return

        late_ans = input("Is booking cancelled less than 2 hours before slot? (y/n): ").strip().lower()
        is_late = (late_ans == "y")
        late_fee = calculate_late_fee(selected["category"], is_late)

        if quoted < selected["min_price_pkr"]:
            status = "Below Min Range"
        elif quoted > selected["max_price_pkr"]:
            status = "Above Max Range (Overcharging Alert)"
        else:
            status = "Within Fair Range"

        print("\n--- Cost & Policy Summary ---")
        print(f"Provider: {selected['provider_name']} ({selected['category']})")
        print(f"Quoted Price: PKR {quoted:.0f} ({status})")
        print(f"Late Cancellation Fee: PKR {late_fee}")

        record = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "area": area,
            "category": selected["category"],
            "service_name": selected["service_name"],
            "provider_id": selected["provider_id"],
            "provider_name": selected["provider_name"],
            "quoted_pkr": quoted,
            "late_cancel_fee_pkr": late_fee,
            "price_status": status,
        }
        save_to_csv(record)

    except ValueError:
        print("\n[Error] Please enter numbers only!")


def view_estimates():
    if not os.path.exists(ESTIMATES_CSV):
        print("\nNo estimates saved yet.")
        return
    print("\n--- Saved Booking Estimates ---")
    with open(ESTIMATES_CSV, "r", encoding="utf-8") as f:
        for row in csv.reader(f):
            print(" | ".join(row))


def main():
    providers = load_providers()
    if not providers:
        return

    while True:
        print("\n==========================================")
        print("  SAHULAT — Booking Cost & Policy Tool")
        print("==========================================")
        print("1. Add Booking Estimate")
        print("2. View Saved Estimates")
        print("3. Exit")

        choice = input("Choose an option (1/2/3): ").strip()
        if choice == "1":
            add_estimate(providers)
        elif choice == "2":
            view_estimates()
        elif choice == "3":
            print("Thank you! Exiting Sahulat tool.")
            break
        else:
            print("[Error] Please choose 1, 2, or 3 only.")


if __name__ == "__main__":
    main()