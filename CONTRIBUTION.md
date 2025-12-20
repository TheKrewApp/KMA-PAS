# Contributing to KMA-PAS

First off, thank you for checking out our statistics library! We appreciate your interest in our exam preparation project.

## 🛑 Please Read: Project Philosophy

**This repository is an academic group project for university exam preparation.**

Our primary goal is to master Python implementation of statistical methods (Confidence Intervals, Regression, MLE, etc.) to prepare for our upcoming exams. Because of this, our contribution policy is stricter than a typical open-source project.

### 👥 For Team Members

Pull Requests are the standard way we collaborate. Please ensure:

1.  **Code is Typed:** All new functions must have Python type hints.
2.  **Linting Passes:** Run `ruff check .` and `black .` before pushing.
3.  **Tests:** If you add a new statistical function, verify it against the R outputs from the lesson files.

### 🌍 For External Contributors

**We generally do not accept Pull Requests (PRs) containing direct code or fixes from outside the team.**

We need to write the code ourselves to ensure we fully understand the underlying math and logic for the exam. Merging external code, even if it is better or more optimized, defeats the purpose of this exercise and could potentially raise academic integrity concerns.

## 💡 How You Can Help

While we are not accepting external code, we **highly value** mentorship and feedback! If you spot a mathematical error, a Python anti-pattern, or a way to optimize our numerical methods, please let us know so we can learn from it.

### Valid ways to contribute:

1.  **Open an Issue:** If you see a bug in our math (e.g., "Your T-Test degrees of freedom calculation is off"), please open an issue explaining _why_ it is wrong.
2.  **Educational Feedback:** If you see us doing something inefficiently in Pandas/Numpy, feel free to share a snippet or a link to documentation in an Issue discussion. **Please explain the concept rather than just providing the solution.**
3.  **Code Review:** Comments on our existing code are very welcome.

### What happens if you submit a Pull Request?

If you are not a team member and you submit a PR, we will likely close it with a polite reminder of this policy. We may ask you to convert your suggestion into an Issue so we can implement the fix manually and learn from the process.

## 📄 License & Usage

This project is licensed under **GPLv3**. You are free to fork this project and use it for your own study or projects.

However, "upstreaming" changes back to this specific repository is restricted as described above.

---

_Thank you for respecting our learning process and academic integrity!_
