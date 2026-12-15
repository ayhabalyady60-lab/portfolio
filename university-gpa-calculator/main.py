import tkinter as tk
from tkinter import messagebox
import json
import os

# ==========================================
# UNIVERSITY GPA MANAGEMENT SYSTEM
# ==========================================

# ملف حفظ بيانات جميع الطلاب
DATA_FILE = "students.json"

# المواد الدراسية
subjects = [
    "Math 0",
    "Math 1",
    "Programming",
    "Introduction to Computers",
    "Physics",
    "Entrepreneurship",
    "Human Rights",
    "English"
]

# الساعات المعتمدة لكل مادة
# Math 0 تدخل في المجموع ولا تدخل في حساب GPA
credit_hours = {
    "Math 0": 0,
    "Math 1": 3,
    "Programming": 3,
    "Introduction to Computers": 3,
    "Physics": 3,
    "Entrepreneurship": 3,
    "Human Rights": 3,
    "English": 3
}

# قاعدة بيانات الطلاب: الرقم الجامعي هو المفتاح
students = {}


# ==========================================
# GPA CALCULATION
# ==========================================

# تحويل درجة المادة من 100 إلى نقاط GPA من 4
def get_grade_point(mark):
    if mark >= 90:
        return 4.0
    elif mark >= 85:
        return 3.7
    elif mark >= 80:
        return 3.3
    elif mark >= 75:
        return 3.0
    elif mark >= 70:
        return 2.7
    elif mark >= 65:
        return 2.3
    elif mark >= 60:
        return 2.0
    elif mark >= 55:
        return 1.7
    elif mark >= 50:
        return 1.0
    return 0.0


# تحديد التقدير بالحروف
def get_letter_grade(gpa):
    if gpa >= 3.7:
        return "A"
    elif gpa >= 3.0:
        return "B"
    elif gpa >= 2.0:
        return "C"
    elif gpa >= 1.0:
        return "D"
    return "F"


# حساب المجموع والمتوسط والنسبة وGPA لطالب واحد
def calculate_results(marks):
    total = sum(marks.values())
    average = total / len(subjects)
    percentage = (total / 800) * 100

    weighted_points = 0
    total_credits = 0

    for subject, mark in marks.items():
        credits = credit_hours[subject]
        weighted_points += get_grade_point(mark) * credits
        total_credits += credits

    gpa = weighted_points / total_credits if total_credits else 0
    letter = get_letter_grade(gpa)

    return {
        "total": total,
        "average": average,
        "percentage": percentage,
        "credits": total_credits,
        "gpa": gpa,
        "letter": letter
    }


# ==========================================
# SAVE AND LOAD STUDENTS
# ==========================================

# حفظ بيانات الطلاب في ملف JSON بجانب البرنامج
def save_students():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, ensure_ascii=False, indent=4)
    except OSError as error:
        messagebox.showerror("Save Error", str(error))


# تحميل بيانات الطلاب عند فتح البرنامج
def load_students():
    global students

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                loaded_data = json.load(file)

            # التأكد من أن الملف يحتوي على قاموس صالح
            students = loaded_data if isinstance(loaded_data, dict) else {}

        except (json.JSONDecodeError, OSError):
            students = {}
            messagebox.showwarning(
                "Data Warning",
                "The saved students file could not be read. A new list will be used."
            )


# ==========================================
# STUDENT FORM
# ==========================================

# قراءة بيانات الطالب والتحقق من الدرجات
def get_student_data():
    student_name = name_entry.get().strip()
    student_id = id_entry.get().strip()

    if not student_name or not student_id:
        messagebox.showerror(
            "Missing Information",
            "Please enter the student name and ID."
        )
        name_entry.focus_set() if not student_name else id_entry.focus_set()
        return None

    marks = {}

    for subject in subjects:
        value = grade_entries[subject].get().strip()

        if value == "":
            messagebox.showerror(
                "Missing Grade",
                f"Please enter the grade for {subject}."
            )
            grade_entries[subject].focus_set()
            return None

        try:
            mark = float(value)
        except ValueError:
            messagebox.showerror(
                "Invalid Grade",
                f"The grade for {subject} must be a number."
            )
            grade_entries[subject].focus_set()
            return None

        if not 0 <= mark <= 100:
            messagebox.showerror(
                "Invalid Grade",
                f"The grade for {subject} must be between 0 and 100."
            )
            grade_entries[subject].focus_set()
            return None

        marks[subject] = mark

    return {
        "name": student_name,
        "id": student_id,
        "marks": marks
    }


# ==========================================
# DISPLAY FUNCTIONS
# ==========================================

# عرض نتائج طالب في صندوق النتائج
def show_results(student_id):
    student = students[student_id]
    results = calculate_results(student["marks"])

    result_text.set(
        f"Student: {student['name']}\n"
        f"Student ID: {student_id}\n\n"
        f"Total: {results['total']:.2f} / 800\n"
        f"Average: {results['average']:.2f} / 100\n"
        f"Percentage: {results['percentage']:.2f}%\n"
        f"Credit Hours: {results['credits']}\n"
        f"GPA: {results['gpa']:.2f} / 4.00\n"
        f"Letter Grade: {results['letter']}"
    )


# تحديث قائمة الطلاب المسجلين
def refresh_student_list(selected_id=None):
    student_listbox.delete(0, tk.END)

    for student_id, student in students.items():
        student_listbox.insert(tk.END, f"{student_id} | {student['name']}")

        if student_id == selected_id:
            index = student_listbox.size() - 1
            student_listbox.selection_set(index)
            student_listbox.see(index)


# ==========================================
# ADD OR UPDATE STUDENT
# ==========================================

# حفظ طالب جديد أو تحديث بيانات طالب موجود
def save_student():
    data = get_student_data()

    if data is None:
        return

    student_id = data["id"]

    # منع استبدال بيانات طالب موجود دون تأكيد
    if student_id in students:
        answer = messagebox.askyesno(
            "Student Already Exists",
            "This Student ID already exists.\n"
            "Do you want to update this student's information?"
        )
        if not answer:
            return

    results = calculate_results(data["marks"])

    students[student_id] = {
        "name": data["name"],
        "marks": data["marks"],
        "results": results
    }

    save_students()
    refresh_student_list(selected_id=student_id)
    show_results(student_id)

    messagebox.showinfo("Success", "Student data saved successfully!")


# ==========================================
# SELECT STUDENT
# ==========================================

# عند اختيار طالب من القائمة، تظهر بياناته ودرجاته
def select_student(event=None):
    selection = student_listbox.curselection()

    if not selection:
        return

    selected_line = student_listbox.get(selection[0])
    student_id = selected_line.split(" | ", 1)[0]

    if student_id not in students:
        return

    student = students[student_id]

    name_entry.delete(0, tk.END)
    name_entry.insert(0, student["name"])

    id_entry.delete(0, tk.END)
    id_entry.insert(0, student_id)

    for subject in subjects:
        grade_entries[subject].delete(0, tk.END)
        grade_entries[subject].insert(0, str(student["marks"][subject]))

    show_results(student_id)


# ==========================================
# DELETE STUDENT
# ==========================================

# حذف الطالب المحدد بعد التأكيد
def delete_student():
    selection = student_listbox.curselection()

    if not selection:
        messagebox.showwarning("No Selection", "Please select a student first.")
        return

    student_id = student_listbox.get(selection[0]).split(" | ", 1)[0]

    answer = messagebox.askyesno(
        "Delete Student",
        "Are you sure you want to delete this student?"
    )

    if answer:
        students.pop(student_id, None)
        save_students()
        refresh_student_list()
        clear_form()
        messagebox.showinfo("Deleted", "Student deleted successfully.")


# ==========================================
# CLEAR FORM
# ==========================================

# تجهيز الخانات لإدخال طالب جديد
def clear_form():
    name_entry.delete(0, tk.END)
    id_entry.delete(0, tk.END)

    for entry in grade_entries.values():
        entry.delete(0, tk.END)

    student_listbox.selection_clear(0, tk.END)
    result_text.set("Enter a new student's information and grades.")
    name_entry.focus_set()


# ==========================================
# ENTER KEY NAVIGATION
# ==========================================

# الانتقال للخانة التالية عند الضغط على Enter
def move_to_next(event):
    current_widget = event.widget

    try:
        current_index = input_fields.index(current_widget)
        next_index = current_index + 1

        if next_index < len(input_fields):
            input_fields[next_index].focus_set()
        else:
            save_button.focus_set()

    except ValueError:
        pass

    return "break"


# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("University GPA Management System")
root.geometry("1050x850")
root.configure(bg="#101827")
root.resizable(False, False)

# تحميل بيانات الطلاب المحفوظة
load_students()


# عنوان البرنامج
title_label = tk.Label(
    root,
    text="UNIVERSITY GPA MANAGEMENT SYSTEM",
    font=("Arial", 20, "bold"),
    fg="#55b9ff",
    bg="#101827"
)
title_label.pack(pady=15)


# ==========================================
# REGISTERED STUDENTS LIST
# ==========================================

list_frame = tk.Frame(root, bg="#1b2940", padx=12, pady=10)
list_frame.pack(fill="x", padx=25, pady=5)

tk.Label(
    list_frame,
    text="REGISTERED STUDENTS",
    fg="#55b9ff",
    bg="#1b2940",
    font=("Arial", 11, "bold")
).pack(anchor="w")

student_listbox = tk.Listbox(
    list_frame,
    height=5,
    width=60,
    font=("Arial", 10),
    bg="#263750",
    fg="white",
    selectbackground="#1688d4"
)
student_listbox.pack(fill="x", pady=5)
student_listbox.bind("<<ListboxSelect>>", select_student)


# ==========================================
# STUDENT INFORMATION
# ==========================================

student_frame = tk.Frame(root, bg="#1b2940", padx=15, pady=12)
student_frame.pack(fill="x", padx=25, pady=5)

tk.Label(
    student_frame,
    text="Student Name:",
    fg="white",
    bg="#1b2940",
    font=("Arial", 11, "bold")
).grid(row=0, column=0, padx=5, pady=7)

name_entry = tk.Entry(student_frame, width=28, font=("Arial", 11))
name_entry.grid(row=0, column=1, padx=5, pady=7)

tk.Label(
    student_frame,
    text="Student ID:",
    fg="white",
    bg="#1b2940",
    font=("Arial", 11, "bold")
).grid(row=0, column=2, padx=5, pady=7)

id_entry = tk.Entry(student_frame, width=18, font=("Arial", 11))
id_entry.grid(row=0, column=3, padx=5, pady=7)


# ==========================================
# SUBJECTS AND GRADES
# ==========================================

grades_frame = tk.Frame(root, bg="#1b2940", padx=15, pady=12)
grades_frame.pack(fill="x", padx=25, pady=10)

tk.Label(
    grades_frame,
    text="SUBJECT",
    font=("Arial", 10, "bold"),
    fg="#55b9ff",
    bg="#1b2940",
    width=34,
    anchor="w"
).grid(row=0, column=0, pady=5)

tk.Label(
    grades_frame,
    text="CREDIT HOURS",
    font=("Arial", 10, "bold"),
    fg="#55b9ff",
    bg="#1b2940",
    width=15
).grid(row=0, column=1, pady=5)

tk.Label(
    grades_frame,
    text="GRADE / 100",
    font=("Arial", 10, "bold"),
    fg="#55b9ff",
    bg="#1b2940",
    width=15
).grid(row=0, column=2, pady=5)

# إنشاء خانة درجة لكل مادة
grade_entries = {}

for row, subject in enumerate(subjects, start=1):
    tk.Label(
        grades_frame,
        text=subject,
        fg="white",
        bg="#1b2940",
        font=("Arial", 10),
        anchor="w",
        width=34
    ).grid(row=row, column=0, sticky="w", pady=4)

    tk.Label(
        grades_frame,
        text=str(credit_hours[subject]),
        fg="#c5d2e5",
        bg="#1b2940",
        font=("Arial", 10),
        width=15
    ).grid(row=row, column=1, pady=4)

    entry = tk.Entry(
        grades_frame,
        width=13,
        justify="center",
        font=("Arial", 10)
    )
    entry.grid(row=row, column=2, pady=4)
    grade_entries[subject] = entry


# ==========================================
# ENTER KEY SETUP
# ==========================================

# ترتيب الانتقال: الاسم ثم الرقم الجامعي ثم درجات المواد
input_fields = [name_entry, id_entry]

for subject in subjects:
    input_fields.append(grade_entries[subject])

for field in input_fields:
    field.bind("<Return>", move_to_next)


# ==========================================
# BUTTONS
# ==========================================

buttons_frame = tk.Frame(root, bg="#101827")
buttons_frame.pack(pady=10)

save_button = tk.Button(
    buttons_frame,
    text="SAVE STUDENT",
    command=save_student,
    bg="#55b9ff",
    fg="#07111e",
    font=("Arial", 10, "bold"),
    padx=15,
    pady=9,
    cursor="hand2"
)
save_button.grid(row=0, column=0, padx=5)

delete_button = tk.Button(
    buttons_frame,
    text="DELETE STUDENT",
    command=delete_student,
    bg="#c0392b",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=15,
    pady=9,
    cursor="hand2"
)
delete_button.grid(row=0, column=1, padx=5)

clear_button = tk.Button(
    buttons_frame,
    text="NEW STUDENT",
    command=clear_form,
    bg="#34445f",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=15,
    pady=9,
    cursor="hand2"
)
clear_button.grid(row=0, column=2, padx=5)


# ==========================================
# RESULTS
# ==========================================

result_frame = tk.Frame(root, bg="#1b2940", padx=15, pady=12)
result_frame.pack(fill="both", expand=True, padx=25, pady=10)

tk.Label(
    result_frame,
    text="STUDENT CALCULATION RESULTS",
    fg="#55b9ff",
    bg="#1b2940",
    font=("Arial", 12, "bold")
).pack(anchor="w")

result_text = tk.StringVar()
result_text.set("Select a student or enter new student data.")

result_label = tk.Label(
    result_frame,
    textvariable=result_text,
    justify="left",
    anchor="w",
    fg="white",
    bg="#1b2940",
    font=("Arial", 11),
    pady=8
)
result_label.pack(fill="both", expand=True)


# ==========================================
# START PROGRAM
# ==========================================

refresh_student_list()
name_entry.focus_set()
root.mainloop()
