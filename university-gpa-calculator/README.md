# University GPA Management System

A GPA calculator project with two versions:

- **Browser app**: Arabic/English interface for student profiles, semester records, weighted semester and cumulative GPA, a GPA trend chart, target-GPA planning with per-course planning, semester and course editing, a configurable retake policy, suggested courses from saved history, grading-scale settings, JSON backup import/export, CSV download, and print-to-PDF.
- **Python desktop app**: Tkinter student manager with local JSON storage.

## Start the browser app

Open [app.html](app.html) in a browser, or deploy this folder as a static website. The app needs no build step or third-party package.

Data is saved in the browser's local storage. Export a JSON backup to transfer records between devices. Automatic cross-device sync needs a configured cloud database and credentials; this version does not connect to one.

## Use the GPA calculator

1. Create a student profile and save it.
2. Add a semester with its courses, credit hours, and marks out of 100.
3. Check the semester GPA, cumulative GPA, credit totals, and trend chart.
4. Set a target GPA and planned future credits to calculate the average GPA needed.
5. Edit the grade thresholds in settings to match the current faculty regulations.
6. Export a JSON backup, download CSV history, or use Print / PDF.

## Grading policy

The bundled scale is an example based on the previous project and is not verified as the official Innovation University grading policy. Check the latest Faculty of Computing & Information Technology regulations and adjust the scale before relying on a result. Course credit hours are entered for each semester because they vary by course. The official faculty page states the program requires 145 credit hours for graduation: https://iu.edu.eg/academics/faculty-of-computer/

## Python desktop version

Requires Python 3 with Tkinter support. Run:

```bash
python main.py
```

The desktop app uses `students.json` in its working directory and retains the original fixed eight-subject example.

## Files

```
app.html     Browser GPA app
index.html   Project landing page
main.py      Tkinter desktop version
README.md    Setup and policy notes
```
