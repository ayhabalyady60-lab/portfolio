# University GPA Management System

A Python desktop application built with **Tkinter** to manage multiple students and calculate each student's total marks, average, percentage, weighted GPA (out of 4.0), and letter grade.

## Features

- Add multiple students using their name and unique Student ID.
- Store each student's grades separately.
- Select a student to view their saved information, grades, and results.
- Update an existing student's information and grades.
- Delete a student after confirmation.
- Automatically save and load student records using a local JSON file.
- Press **Enter** to move from the name field to the ID field and through all subject grade fields.
- Validates missing, non-numeric, and out-of-range grades.
- Calculates total marks, average, percentage, credit-hour-weighted GPA, and letter grade.

## Subjects and Credit Hours

| Subject | Credit Hours |
|---|---:|
| Math 0 | 0 |
| Math 1 | 3 |
| Programming | 3 |
| Introduction to Computers | 3 |
| Physics | 3 |
| Entrepreneurship | 3 |
| Human Rights | 3 |
| English | 3 |
| **Total GPA Credit Hours** | **21** |

Math 0 contributes to total marks, average, and percentage, but is excluded from GPA because it has zero credit hours.

## GPA Scale Used

| Mark | Grade Points |
|---|---:|
| 90–100 | 4.0 |
| 85–89 | 3.7 |
| 80–84 | 3.3 |
| 75–79 | 3.0 |
| 70–74 | 2.7 |
| 65–69 | 2.3 |
| 60–64 | 2.0 |
| 55–59 | 1.7 |
| 50–54 | 1.0 |
| Below 50 | 0.0 |

Weighted GPA formula:

`GPA = sum(grade points × credit hours) / total credit hours`

Letter-grade mapping:
- GPA ≥ 3.7: A
- GPA ≥ 3.0: B
- GPA ≥ 2.0: C
- GPA ≥ 1.0: D
- GPA < 1.0: F

> **Important:** The GPA and letter-grade scales are example rules and have not been verified against the university's official grading policy. Confirm the official scale before using results for academic decisions.

## Requirements

- Python 3
- Tkinter (included with many standard Python installations)

## Run the Project

1. Download or clone this project folder.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

The application opens a desktop window. Browser-based Python editors may not support Tkinter windows.

## Data Storage

Student records are saved in `students.json` in the program's working directory. Keep this file to preserve saved student data. The file is created automatically when the first student is saved.

## Project Structure

```
university-gpa-calculator/
├── index.html
├── main.py
├── README.md
└── students.json (created automatically)
```

## Author

**Islam Reda Salem**  
Computer Science Student — Innovation University
