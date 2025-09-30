# HealthPulse – Symptom Tracking System
# Console-based mini project in Python

import json, os
from datetime import datetime
from collections import Counter

DATA_FILE = "healthpulse_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_data(records):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)

def add_record(records):
    name = input("Enter patient name: ").strip()
    date = input("Enter date (YYYY-MM-DD) [default today]: ").strip()
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")
    symptom = input("Enter symptom/activity: ").strip()
    severity = input("Enter severity (1-5): ").strip()
    try:
        severity = int(severity)
    except:
        severity = None
    notes = input("Notes (optional): ").strip()

    record = {
        "id": int(datetime.now().timestamp()*1000),
        "name": name,
        "date": date,
        "symptom": symptom,
        "severity": severity,
        "notes": notes
    }
    records.append(record)
    print("✅ Record added successfully.")
    return records

def list_records(records):
    if not records:
        print("No records found.")
        return
    for r in records:
        print(f'ID:{r["id"]} | {r["date"]} | {r["name"]} | {r["symptom"]} | Severity:{r.get("severity")} | Notes:{r.get("notes","")}')

def update_record(records):
    rid = input("Enter record ID to update: ").strip()
    for r in records:
        if str(r["id"]) == rid:
            print("Leave blank to keep existing value.")
            r["name"] = input(f'Name [{r["name"]}]: ') or r["name"]
            r["date"] = input(f'Date [{r["date"]}]: ') or r["date"]
            r["symptom"] = input(f'Symptom [{r["symptom"]}]: ') or r["symptom"]
            sev = input(f'Severity [{r.get("severity")}]: ') or r.get("severity")
            r["severity"] = int(sev) if sev else None
            r["notes"] = input(f'Notes [{r.get("notes","")}]: ') or r.get("notes","")
            print("✅ Record updated.")
            return records
    print("Record not found.")
    return records

def delete_record(records):
    rid = input("Enter record ID to delete: ").strip()
    for r in records:
        if str(r["id"]) == rid:
            records.remove(r)
            print("🗑️ Record deleted.")
            return records
    print("Record not found.")
    return records

def analytics(records):
    if not records:
        print("No records for analytics.")
        return
    symptoms = Counter(r["symptom"].lower() for r in records if r["symptom"])
    print("📊 Symptom Frequency:")
    for s, c in symptoms.most_common(5):
        print(f"  {s}: {c}")
    severities = [r["severity"] for r in records if isinstance(r.get("severity"), int)]
    if severities:
        avg = sum(severities) / len(severities)
        print("📈 Average severity:", round(avg, 2))

def main():
    records = load_data()
    while True:
        print("\n==== HealthPulse Menu ====")
        print("1. Add Record")
        print("2. View Records")
        print("3. Update Record")
        print("4. Delete Record")
        print("5. Analytics Summary")
        print("6. Save & Exit")
        choice = input("Choose option: ")

        if choice == "1":
            records = add_record(records)
        elif choice == "2":
            list_records(records)
        elif choice == "3":
            records = update_record(records)
        elif choice == "4":
            records = delete_record(records)
        elif choice == "5":
            analytics(records)
        elif choice == "6":
            save_data(records)
            print("Data saved. Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
