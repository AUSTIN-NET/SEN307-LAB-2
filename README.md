# SEN307-LAB-2: Equivalence Partitioning & Boundary Value Analysis

This repository contains the implementation and `pytest` test suite for **Lab 2** in **SEN 307**.

## Project Structure

* `eligibility.py` — Implements `eligible(age)` to check whether an age falls within `18–60` (Task 2.1: Equivalence Partitioning).
* `test_eligibility.py` — `pytest` tests for `eligible(age)` using one representative value per equivalence class (`15`, `25`, `65`).
* `grading.py` — Implements `grade(score)` for scores in `0–100` returning grades `A–F` (Task 2.2: Standard & Robust Boundary Value Analysis).
* `test_grading.py` — Parameterized `pytest` tests covering standard boundary/adjacent values (`0–100`) and robust out-of-range values (`-1`, `101`).

## Grading Scale Assumption (Task 2.2)

* **70–100:** `A`
* **60–69:** `B`
* **50–59:** `C`
* **45–49:** `D`
* **40–44:** `E`
* **0–39:** `F`
* **Below `0` or above `100`:** Raises `ValueError`

## How to Run the Tests

From the repository root, run:

```bash
python -m pytest -v
