# 🔬 Data Analyzer & Transformer

### 🧬 *Where Python Functions Come Alive*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge&logo=checkmarx&logoColor=white)](https://github.com/HarshalVara86/Functional_Treat)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge&logo=opensourceinitiative&logoColor=white)](LICENSE)
[![Made With Love](https://img.shields.io/badge/Made%20with-%E2%9D%A4%EF%B8%8F-red?style=for-the-badge)](https://github.com/HarshalVara86)

</div>

---

## 🌟 What is Data Analyzer & Transformer?

> A **Python-powered CLI application** that transforms raw number arrays into meaningful insights — built to demonstrate mastery of Python's core functional programming concepts in one elegant, interactive program.

Whether you're crunching stats, sorting chaos into order, or watching recursion unfold in real time — this tool does it all from a clean menu-driven interface. 💡

---

## 🧠 Python Concepts — Visual Mind Map

```
                        🐍 FUNCTIONAL_TREAT
                               │
          ┌────────────────────┼────────────────────┐
          │                    │                    │
    📦 Built-in           🔁 Recursion         λ Lambda
      Functions               │                Functions
          │              Factorial(n)               │
     len()  min()        ┌────┴────┐         Filter / Threshold
     max()  sum()        n=0 → 1   n → n*f(n-1)    │
     sorted()            Base    Recursive      Conditional
          │              Case      Step        Filtering
          │                                         │
   ┌──────┴──────┐                         ┌────────┴────────┐
📊 Data Summary  📈 Statistics          🔍 Values ≥ threshold
  Total Elements   Min / Max             Returns filtered list
  Min / Max / Sum  Sum / Average
  Average          (Multiple returns)
          │
   ┌──────┴──────┐
🔼 Ascending   🔽 Descending
    Sort           Sort
  sorted(data)  sorted(data,
               reverse=True)
```

---

## ✨ Feature Showcase

| # | Feature | Concept Used | Description |
|---|---------|-------------|-------------|
| 1️⃣ | **Input Data** | Arrays / Lists | Dynamically build a 1D array of any size |
| 2️⃣ | **Data Summary** | Built-in Functions | `len()`, `min()`, `max()`, `sum()` at a glance |
| 3️⃣ | **Factorial Calculator** | Recursion | Elegant recursive algorithm — no loops needed |
| 4️⃣ | **Threshold Filter** | Lambda / Conditionals | Filter values above a user-defined threshold |
| 5️⃣ | **Sort Data** | Sorting Algorithms | Ascending & descending with `sorted()` |
| 6️⃣ | **Dataset Statistics** | Multiple Return Values | Full statistical breakdown in one call |
| 7️⃣ | **Exit** | Loop Control | Clean program termination |

---

## 🖥️ Program in Action

<details>
<summary>📸 <strong>Click to view all screenshots</strong></summary>

### 🏠 Main Menu
> The clean, numbered interface welcoming the user.

![Main Menu](s1.png)

---

### 1️⃣ Input Data
> Enter a custom-sized array — data stored dynamically at runtime.

![Input Data](s2.png)

---

### 2️⃣ Data Summary
> Instantly summarizes total elements, min, max, sum, and average using Python's built-ins.

![Data Summary](s3.png)

---

### 3️⃣ Factorial (Recursion)
> The recursive function elegantly computes `5! = 120`.

![Factorial](s4.png)

---

### 4️⃣ Filter by Threshold
> Lambda-powered filtering returns only values meeting the condition.

![Filter](s5.png)

---

### 5️⃣ Sort Data
> Choose ascending or descending — Python's `sorted()` handles the rest.

![Sort](s6.png)

---

### 6️⃣ Dataset Statistics
> Multi-value return gives a complete statistical snapshot.

![Statistics](s7.png)

---

### 7️⃣ Exit
> Friendly goodbye message closes the program gracefully.

![Exit](s8.png)

</details>

---

## 🔬 Code Highlights

### 🔁 Recursive Factorial
```python
def factorial(n):
    if n == 0 or n == 1:
        return 1           # 🛑 Base Case
    return n * factorial(n - 1)   # 🔁 Recursive Call
```

### 📊 Built-in Functions in Action
```python
def total(data):     return len(data)       # Total count
def minimum(data):   return min(data)       # Smallest value
def maximum(data):   return max(data)       # Largest value
def total_sum(data): return sum(data)       # Sum of all
def avg(data):       return sum(data)/len(data)  # Average
```

### 🔍 Lambda-style Threshold Filtering
```python
filtered = [i for i in data if i >= threshold]
```

### ↕️ Ascending & Descending Sort
```python
def ascending():   return sorted(data)
def descending():  return sorted(data, reverse=True)
```

---

## 🗂️ Project Structure

```
📁 Functional_Treat/
│
├── 📄 pr_4.py           # Main Python program
├── 📁 screenshots/      # Output screenshots (s1–s8)
│   ├── s1.png  ── Main Menu
│   ├── s2.png  ── Input Data
│   ├── s3.png  ── Data Summary
│   ├── s4.png  ── Factorial
│   ├── s5.png  ── Filter
│   ├── s6.png  ── Sort
│   ├── s7.png  ── Statistics
│   └── s8.png  ── Exit
└── 📄 README.md         # You're reading this! 😄
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher (uses `match/case` syntax)

### Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/HarshalVara86/Functional_Treat.git

# 2. Navigate into the project
cd Functional_Treat

# 3. Run the program
python pr_4.py
```

> 💡 No external libraries required — pure Python standard library!

---

## 🎯 Key Learning Outcomes

```
✅  Built-in Function Mastery     →  len, min, max, sum, sorted
✅  Recursion Fundamentals        →  Base case + recursive step
✅  Lambda / Conditional Logic    →  Threshold-based filtering
✅  Sorting Techniques            →  Ascending & descending
✅  Multiple Return Values        →  Dataset statistics function
✅  Menu-Driven CLI Design        →  match/case control flow
✅  Dynamic Data Management       →  Runtime list construction
```

---

## 📈 Sample Run

```
Welcome to the data analyzer and transformer program

Main menu:
1. Input data
2. Display data summary (Built-in functions)
3. Calculate factorial (Recursion)
4. Filter data by threshold (Lambda function)
5. Sort data
6. Display dataset statistics (Return multiple values)
7. Exit program

Please enter your choice : 1

Enter size of 1D array: 6
Enter data for 1D array :
Enter elements: 30
Enter elements: 50
Enter elements: 20
Enter elements: 60
Enter elements: 10
Enter elements: 40
Data has been stored successfully!
```

---

## 🤝 Connect with Me

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-HarshalVara86-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/HarshalVara86)

</div>

---

<div align="center">

### ⭐ If this project helped you learn something new, drop a star! It means a lot! ⭐

*Built with 🧠 curiosity and 🐍 Python*

</div>
