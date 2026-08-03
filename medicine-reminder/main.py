from storage import load_medicines, save_medicines
from medicine_manager import add_medicine, view_today_medicines, mark_medicine, view_history, view_missed_medicines, search_by_patient, delete_medicine, clear_all_records

def show_menu():
    print("\n===== MEDICINE REMINDER =====")
    print("1. Add New Medicine")
    print("2. View Today's Medicines")
    print("3. Mark Medicine as Taken")
    print("4. Mark Medicine as Missed")
    print("5. View Missed Medicines")
    print("6. View Full History")
    print("7. Search by Patient")
    print("8. Delete a Medicine Record")
    print("9. Clear All Records")
    print("10. Exit")

def main():
    medicine_list = load_medicines()
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            patient = input("Enter patient name: ")
            medicine_name = input("Enter medicine name: ")
            dosage = input("Enter dosage (example: 500mg): ")
            time = input("Enter time (example: 08:00 AM): ")
            medicine_list = add_medicine(medicine_list, patient, medicine_name, dosage, time)
            save_medicines(medicine_list)

        elif choice == "2":
            view_today_medicines(medicine_list)

        elif choice == "3":
            while True:
                id_input = input("Enter medicine ID to mark as taken: ")
                try:
                    medicine_id = int(id_input)
                    break
                except ValueError:
                    print("That's not a valid number. Please try again.")
            medicine_list = mark_medicine(medicine_list, medicine_id, "taken")
            save_medicines(medicine_list)

        elif choice == "4":
            while True:
                id_input = input("Enter medicine ID to mark as missed: ")
                try:
                    medicine_id = int(id_input)
                    break
                except ValueError:
                    print("That's not a valid number. Please try again.")
            medicine_list = mark_medicine(medicine_list, medicine_id, "missed")
            save_medicines(medicine_list)

        elif choice == "5":
            view_missed_medicines(medicine_list)

        elif choice == "6":
            view_history(medicine_list)

        elif choice == "7":
            patient_name = input("Enter patient name to search: ")
            search_by_patient(medicine_list, patient_name)

        elif choice == "8":
            while True:
                id_input = input("Enter medicine ID to delete: ")
                try:
                    medicine_id = int(id_input)
                    break
                except ValueError:
                    print("That's not a valid number. Please try again.")
            medicine_list = delete_medicine(medicine_list, medicine_id)
            save_medicines(medicine_list)

        elif choice == "9":
            confirm = input("Are you sure you want to clear ALL records? This cannot be undone. (yes/no): ")
            if confirm.lower() == "yes":
                medicine_list = clear_all_records(medicine_list)
                save_medicines(medicine_list)
            else:
                print("Clear cancelled.")

        elif choice == "10":
            print("Goodbye! Stay healthy.")
            break

        else:
            print("Invalid choice. Please try again.")

main()