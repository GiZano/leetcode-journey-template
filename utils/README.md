# 🛠️ Utilities & Templates

This directory contains starter templates and test harnesses to kickstart solving new LeetCode problems.

## 📄 Available Templates

| File | Language | Purpose |
| :--- | :--- | :--- |
| [`template.py`](./template.py) | Python 3 | Docstring metadata template with problem info and Big O analysis |
| [`template.cpp`](./template.cpp) | C++20 | Starter file with common STL headers and class template |
| [`template_test.py`](./template_test.py) | Python 3 | Local unit test runner (table-driven test cases) |
| [`template_test.cpp`](./template_test.cpp) | C++20 | Local test runner with `#ifdef LOCAL` compilation flag |
| [`template.java`](./template.java) | Java | Starter file with `java.util.*` import and class template |
| [`template_test.java`](./template_test.java) | Java | Local test runner (`Main` class, assertions or table-driven) |

---

## Scaffold a file

From the repository root, run:

```bash
python utils/scaffold.py -i 1 -t "Two Sum" -d easy -l py
```

This creates `solutions/easy/0001-two-sum.py` from `template.py` and fills in the problem number, title and date. Use a positive ID and choose `easy`, `medium` or `hard`. The language choices come from the installed `template.<ext>` files (currently `py`, `cpp` and `java`). Run `python utils/scaffold.py --help` to list them.

Existing files are protected by default. Add `--force` only to discard the existing contents and start over. The tool runs offline and generates no solution code.

## 🚀 How to Use

1. **Copy a template** into the appropriate difficulty folder:
   ```bash
   cp utils/template.py solutions/easy/0001-two-sum.py
   # or for C++:
   cp utils/template.cpp solutions/easy/0001-two-sum.cpp
   # or for Java:
   cp utils/template.java solutions/easy/0001-two-sum.java
   ```

2. **Fill in the metadata header** at the top of the file:
   - Make sure `Problem: <Number>. <Title>`, `Time: O(...)`, and `Space: O(...)` are clearly stated.
   - The automated tracking script `update_readme.py` uses these tags to populate your repository's solution tables.

3. *(Optional)* **Append the test harness** (`template_test.py` or `template_test.cpp`) to test your solution locally before submitting to LeetCode:
   - For Python: `python3 solutions/easy/0001-two-sum.py`
   - For C++: `g++ -std=c++20 -DLOCAL solutions/easy/0001-two-sum.cpp -o runner && ./runner`
   - For Java: `javac solutions/easy/0001-two-sum.java && java -ea -cp solutions/easy Main`
