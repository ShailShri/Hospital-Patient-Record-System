import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime

# Store patients as a list of dictionaries
patients = []

# List of doctors
doctors_list = ["Dr. Sharma", "Dr. Verma", "Dr. Gupta", "Dr. Singh"]

# Helper input functions that loop until valid or user cancels (returns None)
def ask_name(prompt="Enter patient's name:", initial=None):
    while True:
        val = simpledialog.askstring("Patient Name", prompt, initialvalue=initial)
        if val is None:
            return None
        val = val.strip()
        if val == "":
            messagebox.showwarning("Input Error", "⚠️ Name cannot be empty. Please enter a name or press Cancel to stop.")
            continue
        return val

def ask_age(prompt="Enter patient's age:", initial=None):
    while True:
        val = simpledialog.askstring("Age", prompt, initialvalue=str(initial) if initial is not None else None)
        if val is None:
            return None
        val = val.strip()
        if val == "":
            messagebox.showwarning("Input Error", "⚠️ Age cannot be empty. Please enter age or press Cancel to stop.")
            continue
        try:
            age = int(val)
            if age < 0:
                messagebox.showwarning("Input Error", "⚠️ Age cannot be negative. Please enter a valid age.")
                continue
            return age
        except ValueError:
            messagebox.showwarning("Input Error", "❌ Age must be a number. Please enter digits only.")

def ask_disease(prompt="Enter disease/illness:", initial=None):
    while True:
        val = simpledialog.askstring("Disease", prompt, initialvalue=initial)
        if val is None:
            return None
        val = val.strip()
        if val == "":
            messagebox.showwarning("Input Error", "⚠️ Disease cannot be empty. Please enter disease or press Cancel to stop.")
            continue
        return val

def ask_doctor(prompt=None, initial=None):
    prompt_text = prompt if prompt is not None else f"Choose doctor from list:\n{', '.join(doctors_list)}"
    while True:
        val = simpledialog.askstring("Doctor", prompt_text, initialvalue=initial)
        if val is None:
            return None
        val = val.strip()
        if val in doctors_list:
            return val
        else:
            messagebox.showwarning("Input Error", f"⚠️ Choose a valid doctor from the list.\nOptions: {', '.join(doctors_list)}")

def ask_phone(prompt="Enter patient's phone number (+91XXXXXXXXXX):", initial=None):
    while True:
        val = simpledialog.askstring("Phone Number", prompt, initialvalue=initial)
        if val is None:
            return None
        val = val.strip()
        # Must start with +91 and have exactly 10 digits after it
        if not val.startswith("+91"):
            messagebox.showwarning("Input Error", "⚠️ Phone must start with +91. Example: +919876543210")
            continue
        rest = val[3:]
        if not rest.isdigit():
            messagebox.showwarning("Input Error", "⚠️ Phone number must contain digits after +91.")
            continue
        if len(rest) != 10:
            messagebox.showwarning("Input Error", "⚠️ Phone number must have exactly 10 digits after +91.")
            continue
        return val

# Function to add a patient (uses helper loops so mistakes re-prompt only that field)
def add_patient():
    name = ask_name()
    if name is None:
        return  # user cancelled

    age = ask_age()
    if age is None:
        return

    disease = ask_disease()
    if disease is None:
        return

    doctor = ask_doctor()
    if doctor is None:
        return

    phone = ask_phone()
    if phone is None:
        return

    admit_date = datetime.now().strftime("%d-%m-%Y")

    patients.append({
        "name": name,
        "age": age,
        "disease": disease,
        "doctor": doctor,
        "phone": phone,
        "admit_date": admit_date
    })
    messagebox.showinfo("Added", f"✅ Patient '{name}' added successfully!")

# Function to update patient details (edit each field with validation loops)
def update_patient():
    if not patients:
        messagebox.showinfo("No Records", "❌ No patients available to update.")
        return

    search_name = simpledialog.askstring("Update Patient", "Enter patient's name to update:")
    if not search_name:
        return

    for p in patients:
        if p["name"].strip().lower() == search_name.strip().lower():
            # For each field, show current value and allow re-entry with validation.
            new_name = ask_name("Enter new name (or Edit current):", initial=p["name"])
            if new_name is None:
                messagebox.showinfo("Aborted", "Update aborted. No changes were made.")
                return

            new_age = ask_age("Enter new age:", initial=p["age"])
            if new_age is None:
                messagebox.showinfo("Aborted", "Update aborted. No changes were made.")
                return

            new_disease = ask_disease("Enter new disease:", initial=p["disease"])
            if new_disease is None:
                messagebox.showinfo("Aborted", "Update aborted. No changes were made.")
                return

            new_doctor = ask_doctor(f"Choose new doctor from list:\n{', '.join(doctors_list)}", initial=p["doctor"])
            if new_doctor is None:
                messagebox.showinfo("Aborted", "Update aborted. No changes were made.")
                return

            new_phone = ask_phone("Enter new phone number (+91XXXXXXXXXX):", initial=p["phone"])
            if new_phone is None:
                messagebox.showinfo("Aborted", "Update aborted. No changes were made.")
                return

            # All fields validated; commit changes
            p["name"] = new_name
            p["age"] = new_age
            p["disease"] = new_disease
            p["doctor"] = new_doctor
            p["phone"] = new_phone
            messagebox.showinfo("Updated", f"✅ Patient '{new_name}' updated successfully!")
            return

    messagebox.showinfo("Not Found", f"❌ Patient '{search_name}' not found.")

# Function to search patient with suggestions
def search_patient():
    if not patients:
        messagebox.showinfo("No Records", "❌ No patients available.")
        return

    name = simpledialog.askstring("Search Patient", "Enter patient's name to search:")
    if not name:
        return

    found = False
    similar_names = []
    for p in patients:
        if p["name"].strip().lower() == name.strip().lower():
            messagebox.showinfo("Patient Found",
                                f"Name: {p['name']}\nAge: {p['age']}\nDisease: {p['disease']}\nDoctor: {p['doctor']}\nPhone: {p['phone']}\nDate of Admission: {p['admit_date']}")
            found = True
            break
        elif name.lower() in p["name"].lower():
            similar_names.append(p["name"])

    if not found:
        if similar_names:
            messagebox.showinfo("Not Found", f"❌ Patient not found. Did you mean: {', '.join(similar_names)}?")
        else:
            messagebox.showinfo("Not Found", "❌ Patient not found.")

# Function to discharge a patient
def discharge_patient():
    if not patients:
        messagebox.showinfo("No Records", "❌ No patients available to discharge.")
        return

    name = simpledialog.askstring("Discharge Patient", "Enter patient's name to discharge:")
    if not name:
        return

    for p in patients:
        if p["name"].strip().lower() == name.strip().lower():
            # Confirm discharge
            if messagebox.askyesno("Confirm", f"Do you really want to discharge '{p['name']}'?"):
                patients.remove(p)
                messagebox.showinfo("Discharged", f"✅ Patient '{name}' discharged successfully!")
            return

    messagebox.showinfo("Not Found", f"❌ Patient '{name}' not found.")

# Function to view all patients date-wise
def view_all_patients():
    if not patients:
        messagebox.showinfo("No Records", "❌ No patients available.")
        return

    sorted_patients = sorted(patients, key=lambda x: datetime.strptime(x['admit_date'], "%d-%m-%Y"))

    report = ""
    for i, p in enumerate(sorted_patients, 1):
        report += f"{i}. Name: {p['name']}, Age: {p['age']}, Disease: {p['disease']}, Doctor: {p['doctor']}, Phone: {p['phone']}, Date: {p['admit_date']}\n"
    messagebox.showinfo("All Patients (Date Wise)", report)

# GUI
root = tk.Tk()
root.title("Hospital Patient Record System")
root.geometry("480x540")

tk.Label(root, text="🏥 Hospital Patient Record System", font=("Arial", 16, "bold")).pack(pady=12)

tk.Button(root, text="Add Patient", command=add_patient, width=35).pack(pady=6)
tk.Button(root, text="Update Patient", command=update_patient, width=35).pack(pady=6)
tk.Button(root, text="Search Patient", command=search_patient, width=35).pack(pady=6)
tk.Button(root, text="Discharge Patient", command=discharge_patient, width=35).pack(pady=6)
tk.Button(root, text="View All Patients", command=view_all_patients, width=35).pack(pady=6)
tk.Button(root, text="Exit", command=root.quit, width=35).pack(pady=12)

root.mainloop()
