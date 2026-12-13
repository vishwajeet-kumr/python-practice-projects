Requirements
Take five subject marks from a student and calculate:

- Total marks.
- Average marks.
- Highest marks.
- Lowest marks.
- Percentage.
- Grade.
- Pass or fail status.
  Assume each subject carries 100 marks and passing requires at least 33 marks in every subject.
  Grading system
  Percentage Grade
  90–100 A+
  80–<90 A
  70–<80 B
  60–<70 C
  50–<60 D
  33–<50 E
  Below 33 or any failed subject F

Expected output
Enter student name: Vishwajeet

Subject 1: 85
Subject 2: 72
Subject 3: 91
Subject 4: 68
Subject 5: 89

---------- RESULT ----------

Name: Vishwajeet
Total: 405/500
Average: 81
Percentage: 81%
Highest: 91
Lowest: 68
Grade: A
Status: PASS

Conditions

- Use at least four functions.
- Functions must accept arguments.
- Use return for calculated results.
- Avoid unnecessary global variables.
- Reject marks outside 0–100.
- Handle non-numeric input.
- Don't follow a project tutorial.
- Don't generate the complete solution using AI.
  Bonus challenge
  After finishing, independently add support for multiple students and identify the highest-scoring student.

This bonus challenge will be your first attempt at skill number 8 — adding a feature without a tutorial.

Your class is the wrong shape for this task, and that's the first thing to fix.

**What's wrong with it**

- Each method just returns the argument it was given, so nothing is calculated. `total_marks(self, Total)` returns whatever you pass in.
- `self.Total = 500` hardcodes a number that should be computed from the marks.
- The task asks for plain functions that take arguments and return results. A class isn't required, and it adds complexity you don't need yet. Drop it and write functions.

**How to proceed, in order**

1. **Decide your data shape first.** After input, you'll have the student's name and a list of 5 marks. Every function receives that list (or a value derived from it) as its argument.

2. **Write the input function first.** It asks for one mark, and it must:
   - loop until the input is valid (`while True`)
   - catch non-numeric input (`try`/`except ValueError`)
   - reject anything outside 0–100
   - `return` the valid number only when it passes

   Test it alone before moving on. Type `abc`, `-5`, `101`, `100`, `0`. Decide whether you accept decimals (`float`) or only whole numbers (`int`).

3. **Write a function that collects all five marks.** It calls your input function 5 times and returns a list. Pass the subject number as an argument so the prompt says "Subject 1", "Subject 2", and so on.

4. **Write the calculation functions, one job each.** Each takes the marks list and returns one value:
   - total, average, highest, lowest: Python has built-ins for all four, so you don't need loops.
   - percentage: with 5 subjects × 100 marks, think about how it relates to the total.
   - Do not print inside these functions. Calculate, return, done.

5. **Write the grade function.** It takes the percentage **and** the marks list, because "any failed subject = F" overrides the percentage. Check the fail condition first, then work down your grade bands with `if`/`elif`. Think about which order the bands should go in so you don't need range checks like `70 <= p < 80` everywhere.

6. **Write the status function.** It takes the marks list and returns PASS or FAIL. Pass requires every subject ≥ 33. Python has a built-in that checks "is this true for all items", so look up `all()`.

7. **Write `main()`.** It asks for the name, calls the collector, calls each calculator, and prints the result block in the exact format from the task. Finish with the `if __name__ == "__main__":` guard.

8. **Test these cases:**
   - the sample (85, 72, 91, 68, 89) must give 405, 81, A, PASS
   - all 100s: A+
   - one subject at 32 with the rest at 95: F, FAIL
   - exactly 33 in every subject: E, PASS
   - exactly 90% and exactly 80%: boundary grades

**Bonus (do it after everything above works)**

- Wrap your single-student flow in a function that returns a result (name, total, percentage, grade, status).
- Ask "how many students?", loop that many times, and store each result in a list.
- To find the top scorer, look up how `max()` takes a `key=` argument. It lets you compare by percentage while keeping the whole record.
- Think about ties: what should happen if two students have the same top percentage?

Start with step 2 and paste your input function when it's done. I'll review it and point out bugs without rewriting it.
