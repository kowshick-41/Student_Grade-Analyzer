# Student Grade Analyzer (Python)

A command-line Python application that analyzes student marks and generates
performance reports.

## Features
- Enter marks for any number of students and subjects (with input validation)
- Calculates total and average marks
- Assigns letter grades (A+ to F)
- Determines pass/fail (must score at least 40 in every subject)
- Individual report cards
- Class summary: rank list, topper, lowest scorer, class average,
  pass percentage, subject averages and grade distribution
- Built-in sample data for a quick demo

## Concepts Used
Variables, data types, conditionals, loops, functions, lists, dictionaries.

## How to Run
```bash
python main.py
```
Choose **1** to enter your own data or **2** to run the demo.

## Sample Output (demo mode)
```
=============================================
      STUDENT GRADE ANALYZER
=============================================
1. Enter data manually
2. Use sample data (demo)
Choose an option (1-2): 
=============================================
Report Card: Asha
=============================================
  Maths                 92/100
  Science               88/100
  English               95/100
---------------------------------------------
  Total   : 275/300
  Average : 91.67%
  Grade   : A+
  Status  : PASS

=============================================
Report Card: Ravi
=============================================
  Maths                 67/100
  Science               72/100
  English               58/100
---------------------------------------------
  Total   : 197/300
  Average : 65.67%
  Grade   : C
  Status  : PASS

=============================================
Report Card: Meena
=============================================
  Maths                 35/100  <-- below pass mark
  Science               60/100
  English               48/100
---------------------------------------------
  Total   : 143/300
  Average : 47.67%
  Grade   : F
  Status  : FAIL

=============================================
Report Card: Kiran
=============================================
  Maths                 78/100
  Science               81/100
  English               69/100
---------------------------------------------
  Total   : 228/300
  Average : 76.0%
  Grade   : B
  Status  : PASS

#############################################
CLASS PERFORMANCE SUMMARY
#############################################

Rank list:
  Rank  Name              Total   Avg %   Grade  Status
  1     Asha              275     91.67   A+     PASS
  2     Kiran             228     76.0    B      PASS
  3     Ravi              197     65.67   C      PASS
  4     Meena             143     47.67   F      FAIL

Topper         : Asha (275 marks)
Lowest scorer  : Meena (143 marks)
Class average  : 70.25%
Passed / Failed: 3 / 1 (75.0% pass rate)

Subject averages:
  Maths                68.0
  Science              75.25
  English              67.5

Grade distribution:
  A+  * (1)
  B   * (1)
  C   * (1)
  F   * (1)

Thank you for using Student Grade Analyzer!
```

## Grading Scale
| Average | Grade |
|---------|-------|
| 90+     | A+    |
| 80-89   | A     |
| 70-79   | B     |
| 60-69   | C     |
| 50-59   | D     |
| 40-49   | E     |
| < 40 or any subject < 40 | F |

## Possible Improvements
- Save reports to a CSV/text file
- Add charts with matplotlib
- Build a GUI or web version

## Author
Kowshick G
