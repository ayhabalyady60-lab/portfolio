import tkinter as tk
from tkinter import messagebox

# قائمة المواد التي سيدخل الطالب درجاتها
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

# عدد الساعات المعتمدة لكل مادة
# Math 0 لا تدخل في حساب GPA لأنها بدون ساعات معتمدة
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

# تحديد التقدير بالحروف بناءً على المعدل التراكمي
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

# حساب المجموع والمتوسط والنسبة وGPA وعرض النتائج
def calculate():
    student_name = name_entry.get().strip()
    student_id = id_entry.get().strip()

    if not student_name or not student_id:
        messagebox.showerror("Missing Information", "Please enter the student name and ID.")
        return

    marks = {}

    # قراءة الدرجات والتأكد أنها أرقام من 0 إلى 100
    for subject in subjects:
        value = grade_entries[subject].get().strip()

        if value == "":
            messagebox.showerror("Missing Grade", f"Please enter the grade for {subject}.")
            return

        try:
            mark = float(value)
        except ValueError:
            messagebox.showerror("Invalid Grade", f"The grade for {subject} must be a number.")
            return

        if mark < 0 or mark > 100:
            messagebox.showerror("Invalid Grade", f"The grade for {subject} must be between 0 and 100.")
            return

        marks[subject] = mark

    # حساب مجموع درجات المواد الثمانية والنسبة والمتوسط
    total = sum(marks.values())
    average = total / len(subjects)
    percentage = (total / (len(subjects) * 100)) * 100

    # حساب GPA الموزون بالساعات المعتمدة مع تجاهل Math 0
    weighted_points = 0
    total_credits = 0

    for subject, mark in marks.items():
        credits = credit_hours[subject]
        weighted_points += get_grade_point(mark) * credits
        total_credits += credits

    gpa = weighted_points / total_credits if total_credits else 0
    letter = get_letter_grade(gpa)

    # عرض النتائج النهائية في واجهة البرنامج
    result_text.set(
        f"Student: {student_name}\n"
        f"Student ID: {student_id}\n"
        f"Total: {total:.2f} / 800\n"
        f"Average: {average:.2f} / 100\n"
        f"Percentage: {percentage:.2f}%\n"
        f"Credit Hours: {total_credits}\n"
        f"GPA: {gpa:.2f} / 4.00\n"
        f"Letter Grade: {letter}"
    )

# مسح البيانات لإدخال درجات طالب آخر
def clear_all():
    name_entry.delete(0, tk.END)
    id_entry.delete(0, tk.END)

    for entry in grade_entries.values():
        entry.delete(0, tk.END)

    result_text.set("Enter the grades, then click CALCULATE RESULTS.")

# إعداد النافذة الرئيسية
root = tk.Tk()
root.title("University GPA Calculator")
root.geometry("760x780")
root.configure(bg="#101827")
root.resizable(False, False)

# عنوان البرنامج
title_label = tk.Label(
    root,
    text="UNIVERSITY GPA CALCULATOR",
    font=("Arial", 20, "bold"),
    fg="#55b9ff",
    bg="#101827"
)
title_label.pack(pady=15)

# إطار بيانات الطالب
student_frame = tk.Frame(root, bg="#1b2940", padx=15, pady=12)
student_frame.pack(fill="x", padx=25, pady=5)

tk.Label(student_frame, text="Student Name:", fg="white", bg="#1b2940",
         font=("Arial", 11, "bold")).grid(row=0, column=0, sticky="w", padx=5, pady=7)
name_entry = tk.Entry(student_frame, width=28, font=("Arial", 11))
name_entry.grid(row=0, column=1, padx=5, pady=7)

tk.Label(student_frame, text="Student ID:", fg="white", bg="#1b2940",
         font=("Arial", 11, "bold")).grid(row=0, column=2, sticky="w", padx=5, pady=7)
id_entry = tk.Entry(student_frame, width=18, font=("Arial", 11))
id_entry.grid(row=0, column=3, padx=5, pady=7)

# إطار المواد والدرجات
grades_frame = tk.Frame(root, bg="#1b2940", padx=15, pady=12)
grades_frame.pack(fill="x", padx=25, pady=10)

tk.Label(grades_frame, text="SUBJECT", font=("Arial", 10, "bold"),
         fg="#55b9ff", bg="#1b2940", width=34, anchor="w").grid(row=0, column=0, pady=5)
tk.Label(grades_frame, text="CREDIT HOURS", font=("Arial", 10, "bold"),
         fg="#55b9ff", bg="#1b2940", width=15).grid(row=0, column=1, pady=5)
tk.Label(grades_frame, text="GRADE / 100", font=("Arial", 10, "bold"),
         fg="#55b9ff", bg="#1b2940", width=15).grid(row=0, column=2, pady=5)

# إنشاء صف وخانة درجة لكل مادة
grade_entries = {}

for row, subject in enumerate(subjects, start=1):
    tk.Label(grades_frame, text=subject, fg="white", bg="#1b2940",
             font=("Arial", 10), anchor="w", width=34).grid(row=row, column=0, sticky="w", pady=4)

    tk.Label(grades_frame, text=str(credit_hours[subject]), fg="#c5d2e5",
             bg="#1b2940", font=("Arial", 10), width=15).grid(row=row, column=1, pady=4)

    entry = tk.Entry(grades_frame, width=13, justify="center", font=("Arial", 10))
    entry.grid(row=row, column=2, pady=4)
    grade_entries[subject] = entry

# أزرار حساب النتائج ومسح البيانات
buttons_frame = tk.Frame(root, bg="#101827")
buttons_frame.pack(pady=10)

calculate_button = tk.Button(
    buttons_frame, text="CALCULATE RESULTS", command=calculate,
    bg="#55b9ff", fg="#07111e", font=("Arial", 11, "bold"),
    padx=18, pady=9, cursor="hand2"
)
calculate_button.grid(row=0, column=0, padx=8)

clear_button = tk.Button(
    buttons_frame, text="CLEAR ALL", command=clear_all,
    bg="#34445f", fg="white", font=("Arial", 11, "bold"),
    padx=18, pady=9, cursor="hand2"
)
clear_button.grid(row=0, column=1, padx=8)

# صندوق عرض النتائج
result_frame = tk.Frame(root, bg="#1b2940", padx=15, pady=12)
result_frame.pack(fill="both", expand=True, padx=25, pady=10)

tk.Label(result_frame, text="CALCULATION RESULTS", fg="#55b9ff",
         bg="#1b2940", font=("Arial", 12, "bold")).pack(anchor="w")

result_text = tk.StringVar()
result_text.set("Enter the grades, then click CALCULATE RESULTS.")

result_label = tk.Label(
    result_frame, textvariable=result_text, justify="left",
    anchor="w", fg="white", bg="#1b2940",
    font=("Arial", 11), pady=8
)
result_label.pack(fill="both", expand=True)

# تشغيل البرنامج واستقبال تفاعل المستخدم
root.mainloop()
