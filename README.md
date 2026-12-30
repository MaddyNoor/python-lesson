# Python Learning Project

Beginner lessons for Python, NumPy, Pandas, APIs, and async programming.
Comments and printed explanations are written in Roman Urdu.

## Project structure

```text
Start/
├── .venv/                  # Local virtual environment; not shared or committed
├── data/                   # Practice files used by lessons
│   ├── pandas_students.csv
│   └── student_notes.txt
├── lessons/                # One runnable Python file per lesson
│   ├── 01_python_basics.py
│   ├── 02_oop_files.py
│   ├── 03_numpy_basics.py
│   ├── 04_pandas_basics.py
│   ├── 05_apis_json_async.py
│   ├── 06_build_api_to_csv.py
│   ├── 07_math_review.py
│   └── 08_tokens_tiktoken.py
├── requirements.txt        # Third-party packages needed by the lessons
└── README.md               # Setup and run instructions
```

`lessons/` mein code, `data/` mein input/output files, aur project root mein
environment/package setup rakha hai. `.venv` sirf isi computer par hota hai;
`.gitignore` usay source files ke saath mix hone se bachata hai.

## Setup in VS Code (PowerShell)

Project root (`E:\Python\Start`) par terminal khol kar:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

VS Code mein `Ctrl+Shift+P` dabao, **Python: Select Interpreter** chuno, aur
project ke `.venv` wala interpreter select karo.

## Run a lesson

Commands project root se chalayein, venv active ho:

```powershell
python lessons/01_python_basics.py
python lessons/02_oop_files.py
python lessons/03_numpy_basics.py
python lessons/04_pandas_basics.py
python lessons/05_apis_json_async.py
python lessons/06_build_api_to_csv.py
python lessons/07_math_review.py
python lessons/08_tokens_tiktoken.py
```

API lesson ko internet chahiye; woh `requests` se aik post aur `httpx` ke saath
`asyncio.gather` se teen posts mangwata hai. Baqi lessons local examples hain.
Build lesson public API se posts fetch karta hai, Pandas se clean karta hai,
aur `data/api_posts_clean.csv` mein save karta hai.

Token lesson `tiktoken` se text encode karta hai, token IDs aur count dikhata
hai, phir input mein aapka apna text bhi count kar sakta hai. Token count
encoding/model ke mutabiq badal sakta hai; yeh example `gpt-4o-mini` mapping
use karta hai. Chat API requests mein message formatting ka extra overhead ho
sakta hai, is liye raw text ka count total request count se farq ho sakta hai.

## One-hour review plan

- 10 minutes: Python variables, loops, functions, lists/dicts ka quick review.
- 15 minutes: `07_math_review.py` mein vectors, matrices, dot product, aur equations.
- 15 minutes: die probability aur simulation examples.
- 15 minutes: mean, median, standard deviation aur pehle lessons ki practice.
- 5 minutes: neeche diye quick review questions khud solve karo.

## Career: apna pehla GitHub repo

Project root mein pehle Git repo initialize karke commit banao:

```powershell
git init -b main
git add .
git commit -m "Add Python learning lessons"
```

GitHub par **New repository** kholo. Empty repository banao (README ya license
auto-add mat karo, kyun ke yahan README pehle se hai). GitHub tumhein repo URL
dega. Us URL ke saath:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```

`YOUR-USERNAME` aur `YOUR-REPO` ko apne GitHub values se replace karo. `.venv`
aur generated API CSV `.gitignore` mein hain, is liye woh upload nahi honge.

Packages ko baad mein dobara install karne ke liye:

```powershell
python -m pip install -r requirements.txt
```
