# String Calculator (TDD Kata) — Python

This repository contains an implementation of the **String Calculator Kata**, completed with a focus on:

- **Test-Driven Development (TDD)**
- Clean, expressive code
- Edge-case handling
- Production-readiness

---

## Approach

- Followed the three laws of TDD:
  1. Write only enough test code to fail.  
  2. Write only enough production code to make the failing test pass.  
  3. Iterate in small steps with frequent commits.  

- The commit history shows incremental progress:
  - Empty string handling  
  - Single and multiple numbers  
  - Support for newlines and custom delimiters  
  - Validation for negatives with clear error reporting  
  - Ignoring numbers > 1000  

- Code is simple, readable, and extendable for future requirements.

---

## Features

- Default delimiters: `,` and `\n`  
- Custom delimiter header:  
  - Single character: `//;\n1;2`  
  - Multiple / multi-char: `//[***][%]\n1***2%3`  
- Negative numbers raise a descriptive error  
- Numbers > 1000 are ignored  
- Input length safeguard (`MAX_INPUT_LEN`)  

---

## Running the Tests

Using a virtual environment is recommended:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q --cov=string_calculator
