# University GPA Calculator

A Python desktop application built with **Tkinter** to calculate a student's total marks, average, percentage, weighted GPA (out of 4.0), and overall letter grade.

## Features

- Student name and Student ID fields.
- Eight predefined subjects.
- Calculates total marks out of 800.
- Calculates average mark out of 100 and overall percentage.
- Calculates weighted GPA out of 4.0 using credit hours.
- Displays an overall letter grade: A, B, C, D, or F.
- Validates missing, non-numeric, and out-of-range grades.
- Clear All button to reset the form.
- Arabic comments explain the main code sections.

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

Math 0 contributes to the total marks, average, and percentage, but is excluded from GPA because it has zero credit hours.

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

The weighted GPA formula is:

`GPA = sum(grade points × credit hours) / total credit hours`

Overall letter-grade mapping used by this project:
- GPA ≥ 3.7: A
- GPA ≥ 3.0: B
- GPA ≥ 2.0: C
- GPA ≥ 1.0: D
- GPA < 1.0: F

> **Important:** The GPA and letter-grade scales above are configurable example rules and have not been verified against an official university grading policy. Confirm the official scale before using results for academic decisions.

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

Tkinter opens a desktop window, so this application needs a Python environment that supports graphical windows. Many browser-based Python editors cannot display Tkinter windows.

## Project Structure

```
university-gpa-calculator/
├── index.html
├── main.py
└── README.md
```

## Author

**Islam Reda Salem**  
Computer Science Student — Innovation University
