# Grade Calculator

A small Python program that calculates the **average** of a list of marks and gives the matching **letter grade**.

```bash
python grades.py 75 80 62
```

```
Average: 72.33
Grade:   B
```

## How it should work

**Average:** the sum of the marks divided by the number of marks.

**Letter grade** (marks are out of 100):

| Mark | Grade |
|------|-------|
| 80 and above | A |
| 70 to 79 | B |
| 60 to 69 | C |
| 50 to 59 | D |
| Below 50 | F |

---

# Examination

The program has **two bugs**. Each bug makes one automatic check (CI) fail:

| Check | Test file | Function tested |
|-------|-----------|-----------------|
| **1 - Test average** | `test_average.py` | `average` |
| **2 - Test letter grade** | `test_letter_grade.py` | `letter_grade` |

Your job is to fix both bugs and send your work in a **pull request** with two green checks ✅✅.

## Rules

- Edit **only** `grades.py`. Do not change the test files or the files in `.github/`.
- Clone with **SSH**.
- Work on the `main` branch of your fork.
- Use the **exact** commit messages given below.
- This is individual work.

## Tasks

### Task 1: Set up

1. Fork this repository.
2. Enable Actions on your fork (**Actions** tab).
3. Clone **your fork** using SSH.

### Task 2: Fix the average

The check **1 - Test average** fails. Find the bug in the `average` function and fix it.

Commit with the message `Fix average calculation` and push.

### Task 3: Open the pull request

Open a pull request from your fork to `honorezemagho/grade-calculator`.

Title: `Exam - Your Full Name - Your Matricule`

At this point, check 1 must be green ✅ and check 2 is still red ❌.

### Task 4: Fix the letter grade

The check **2 - Test letter grade** fails. Compare the `letter_grade` function with the table above, find the bug and fix it.

Commit with the message `Fix letter grade threshold` and push to the **same** pull request.

Both checks must now be green ✅✅.

### Task 5: Ask for the review

Comment on your pull request and mention `@honorezemagho` to say it is ready for review.

## What will be marked

- [ ] The pull request comes from your fork, with the correct title
- [ ] The repository was cloned with SSH
- [ ] Two separate commits with the exact messages, in the right order
- [ ] Only `grades.py` was changed
- [ ] **1 - Test average** is green ✅
- [ ] **2 - Test letter grade** is green ✅
- [ ] `@honorezemagho` is mentioned in a comment

## Notes

- To find a bug, click **Details** next to the failing check and read the message.
- If the checks on your pull request say **"waiting for approval"**, look at the **Actions** tab of your fork to see the results.
- To run the tests on your computer: `pip install pytest`, then `pytest`.
