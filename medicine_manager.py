import datetime

def add_medicine(medicine_list, patient, medicine_name, dosage, time):
    if len(medicine_list) == 0:
        new_id = 1
    else:
        highest_id = 0
    for item in medicine_list:
        if item["id"] > highest_id:
            highest_id = item["id"]
    new_id = highest_id + 1
    new_entry = {
        "id": new_id,
        "patient": patient,
        "medicine": medicine_name,
        "dosage": dosage,
        "time": time,
        "date": str(datetime.date.today()),
        "status": "pending"
    }
    medicine_list.append(new_entry)
    print("Medicine added successfully!")
    return medicine_list

def view_today_medicines(medicine_list):
    today = str(datetime.date.today())
    found = False
    print("\n--- Today's Medicines ---")
    for item in medicine_list:
        if item["date"] == today:
            found = True
            print(str(item["id"]) + ". " + item["patient"] + " - " + item["medicine"] + " (" + item["dosage"] + ") at " + item["time"] + " - Status: " + item["status"])
    if found == False:
        print("No medicines scheduled for today.")

def mark_medicine(medicine_list, medicine_id, new_status):
    updated = False
    for item in medicine_list:
        if item["id"] == medicine_id:
            item["status"] = new_status
            updated = True
    if updated:
        print("Medicine status updated to " + new_status + ".")
    else:
        print("Medicine ID not found.")
    return medicine_list

def view_missed_medicines(medicine_list):
    print("\n--- Missed Medicines ---")
    found = False
    for item in medicine_list:
        if item["status"] == "missed":
            found = True
            print(str(item["id"]) + ". " + item["patient"] + " - " + item["medicine"] + " at " + item["time"])
    if found == False:
        print("No missed medicines.")

def view_history(medicine_list):
    print("\n--- Medicine History ---")
    if len(medicine_list) == 0:
        print("No records found.")
        return
    for item in medicine_list:
        print(str(item["id"]) + ". " + item["date"] + " - " + item["patient"] + " - " + item["medicine"] + " - Status: " + item["status"])

def search_by_patient(medicine_list, patient_name):
    print("\n--- Medicines for " + patient_name + " ---")
    found = False
    for item in medicine_list:
        if item["patient"].lower() == patient_name.lower():
            found = True
            print(str(item["id"]) + ". " + item["medicine"] + " (" + item["dosage"] + ") at " + item["time"] + " - Status: " + item["status"])
    if found == False:
        print("No medicines found for this patient.")

def delete_medicine(medicine_list, medicine_id):
    found = False
    for item in medicine_list:
        if item["id"] == medicine_id:
            medicine_list.remove(item)
            found = True
            break
    if found:
        print("Medicine record deleted.")
    else:
        print("Medicine ID not found.")
    return medicine_list

def clear_all_records(medicine_list):
    medicine_list.clear()
    print("All records have been cleared.")
    return medicine_list