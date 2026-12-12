# Day-by-day index

**How to use this:** it is an index, not a promise. Pick the day, do the work, push. Do not read ahead — the detail for each day is written when you get there, because your pace will change and this table will drift.

**Rules that never change:**

- Every 7th day (14, 21, 28 …) is a rest day. No tasks. It is not a catch-up day unless something is genuinely unfinished.
- If you miss a day, the day number does not advance. Nothing is compressed.
- Every day ends with a commit and a `daily_log.md` line.
- Days beyond week 8 are provisional. They will be rewritten as you get closer.

**Daily shape during Phase 1 (about 4h 30m):** 60m learn · 90m build · 40m extra practice · 40m maths · 25m DSA · 15m push.

---

## Phase 1 — Python, properly (Days 9–28)

### Week 2 — files, CSV, exceptions, classes

| Day | Topic | Build |
|---|---|---|
| 9 | CSV: `csv.reader`, `DictReader`, `DictWriter`, `newline=""` | `csv_stats.py` → `summary.csv` with per-subject average/min/max |
| 10 | `try` / `except` / `else` / `finally`, raising your own errors | Harden `csv_stats.py` against missing files and bad rows |
| 11 | Classes: `__init__`, methods, `self` | `Student` class with `average()` and `passed()` |
| 12 | Objects in lists, `__str__`, comparing instances | `BankAccount` class: deposit, withdraw, refuse overdraft |
| 13 | Combining everything: CSV → objects → computation → file | Grade manager: load `scores.csv`, build `Student` objects, class average, save report |
| 14 | **REST** | — |

### Week 3 — modules, JSON, APIs, tests, git

| Day | Topic | Build |
|---|---|---|
| 15 | Modules, imports, `venv`, `pip`, `requirements.txt`, project layout | Restructure the repo into `practice/` and `projects/`, add `requirements.txt` |
| 16 | JSON: `json.load`, `json.dump`, config files | Save and reload the contact book as JSON |
| 17 | `requests`, HTTP status codes, JSON APIs | Fetch a public API, save the response to CSV |
| 18 | `pytest`: test functions, `assert`, fixtures basics | Three tests on the grade manager |
| 19 | Git: branches, `.gitignore`, meaningful commits, reverting | Feature branch for the grade manager, merge it back |
| 20 | `argparse`, `sys.argv`, command-line tools | Turn `csv_stats.py` into a tool that takes a file path argument |
| 21 | **REST** | — |

### Week 4 — quality and consolidation

| Day | Topic | Build |
|---|---|---|
| 22 | Rewrite from memory — no looking | Rewrite `word_counter.py` and the grade manager |
| 23 | Type hints, docstrings, `ruff` | Clean up the grade manager until `ruff` is silent |
| 24 | Integration: files + JSON + API in one program | CLI tool that fetches, cleans, saves, and reports |
| 25 | Tests for the CLI tool | Five tests, including one failure case |
| 26 | README writing, screenshots, run instructions | Project-quality README for the grade manager |
| 27 | Review weak spots + Phase 1 self-check | Redo the two exercises you found hardest, from scratch |
| 28 | **REST** | — |

---

## Phase 2 — NumPy, Pandas, plotting (Days 29–56)

| Day | Topic | Build |
|---|---|---|
| 29 | NumPy arrays, shape, dtype, `arange`, `zeros` | Array basics drills |
| 30 | Indexing and slicing, 1D and 2D | Slice a 2D array every way you can |
| 31 | Vectorised math, `sum`/`mean`/`max` with `axis` | Recompute Day 9's statistics in NumPy |
| 32 | Broadcasting, `dot`, `@` | Matrix multiplication by hand, checked with NumPy |
| 33 | NumPy practice | Rewrite `csv_stats.py` without Pandas |
| 34 | NumPy review | Notes: five things NumPy does that lists can't |
| 35 | **REST** | — |
| 36 | Pandas: `read_csv`, `head`, `info`, `describe`, filtering | Load and inspect a real dataset |
| 37 | `groupby`, `sort_values`, `value_counts` | Grouped summary of the dataset |
| 38 | `merge`, missing data, dtypes, `fillna`/`dropna` | Join two tables, handle nulls |
| 39 | Pandas practice | Clean one genuinely messy dataset |
| 40 | Pandas review | Notes: when Pandas is the wrong tool |
| 41 | Matplotlib object-oriented API | Line, scatter, bar, histogram with `fig, ax` |
| 42 | **REST** | — |
| 43 | Seaborn: `histplot`, `boxplot`, `heatmap`, `pairplot` | The seven plots from the roadmap |
| 44 | Plot practice | Plot the cleaned dataset four ways |
| 45 | **Project A** — choose dataset, clean it | Cleaning notebook/script |
| 46 | **Project A** — EDA plots | Seven plots, each answering a question |
| 47 | **Project A** — Streamlit app | Working app with filters |
| 48 | **Project A** — written findings | 300 words: what the data says |
| 49 | **REST** | — |
| 50 | **Project A** — README and deploy | Live URL |
| 51 | SQL revision | Joins and `GROUP BY` without looking |
| 52 | Buffer / catch-up | Whatever slipped |
| 53 | Phase 2 review | Self-check against the roadmap |
| 54 | Linear regression on paper | Derive the normal equation |
| 55 | Linear regression in NumPy | Closed-form implementation |
| 56 | **REST** | — |

---

## Phase 3 — Classical ML from scratch (Days 57–84)

| Day | Topic | Build |
|---|---|---|
| 57 | Gradient descent | Linear regression by gradient descent, from scratch |
| 58 | Logistic regression: sigmoid, log loss | Forward pass implementation |
| 59 | Logistic regression: gradient | Training loop that converges |
| 60 | k-nearest neighbours | kNN from scratch |
| 61 | Metrics: precision, recall, F1 | Implement each from scratch |
| 62 | Confusion matrix, ROC, AUC | Plot and compute AUC by hand |
| 63 | **REST** | — |
| 64 | Train/validation/test split, leakage | Demonstrate leakage with a broken split |
| 65 | k-fold cross-validation | Implement k-fold yourself |
| 66 | sklearn: linear and logistic regression | Match your from-scratch numbers |
| 67 | sklearn: trees and forests, feature importance | Compare against logistic regression |
| 68 | Regularisation: ridge, lasso | Show overfitting disappearing |
| 69 | Bias–variance, why accuracy misleads | Write the explanations in your own words |
| 70 | **REST** | — |
| 71–76 | **Project B** — end-to-end tabular model | Data → features → model → threshold |
| 77 | **REST** | — |
| 78 | **Project B** — pytest | Tests for loading, features, prediction |
| 79 | **Project B** — typing and `ruff` | Clean codebase |
| 80 | **Project B** — FastAPI `/predict` | Working endpoint |
| 81 | **Project B** — error analysis | Where the model fails and why |
| 82 | **Project B** — README | A stranger can run it |
| 83 | **Project B** — write-up and deploy | Live link + 500 words |
| 84 | **REST** | — |

---

## Phase 4 — Deep learning (Days 85–112)

| Day | Topic | Build |
|---|---|---|
| 85 | Derivatives, chain rule, partial derivatives | Hand-derive a small composite function |
| 86 | Backpropagation on paper | Derive gradients for a 2-layer net |
| 87 | MLP forward pass in NumPy | Matrix shapes work end to end |
| 88 | MLP backward pass in NumPy | Manual gradients, checked numerically |
| 89 | Train the MLP | Loss decreases on a toy dataset |
| 90 | Debug and tune | Learning rate experiments |
| 91 | **REST** | — |
| 92 | PyTorch: tensors, `autograd` | Same maths as Day 87, now automatic |
| 93 | `nn.Module`, loss, optimiser | Rebuild the MLP in PyTorch |
| 94 | `Dataset`, `DataLoader`, batching | Working data pipeline |
| 95 | Training loop, validation loop | Full train/eval cycle |
| 96 | Overfitting controls: dropout, early stopping, weight decay | Ablation table |
| 97 | Learning curves and error analysis | Diagnose underfit vs overfit |
| 98 | **REST** | — |
| 99–104 | **Project C** — network on a real dataset | Compare against Project B baseline |
| 105 | **REST** | — |
| 106 | **Project C** — tests | Data and prediction path covered |
| 107 | **Project C** — packaging | `src/`, requirements, clean imports |
| 108 | **Project C** — Docker | Image builds and runs |
| 109 | **Project C** — error analysis | Confusion examples, failure modes |
| 110 | **Project C** — README | Reproducible instructions |
| 111 | **Project C** — write-up and deploy | Live link + 500 words |
| 112 | **REST** | — |

---

## Phase 5 — Attention and applied systems (Days 113–140)

| Day | Topic | Build |
|---|---|---|
| 113 | Attention: queries, keys, values, scaling | Worked example on paper |
| 114 | Implement scaled dot-product attention | PyTorch, tested against a naive loop |
| 115 | Multi-head attention, positional encoding | Transformer block |
| 116 | Read "Attention Is All You Need" properly | Five-line summary per section |
| 117 | LLM APIs, structured JSON output | Working script with validation |
| 118 | Prompt design and evaluation basics | Small eval set with scores |
| 119 | **REST** | — |
| 120 | RAG: chunking, embeddings, retrieval | Retrieval over your own notes |
| 121 | Tool use / function calling | One tool the model can call |
| 122 | Evaluation harness | Automated scoring of the pipeline |
| 123–125 | **Project D** — predict → decide → act | Model + rules + LLM action |
| 126 | **REST** | — |
| 127 | **Project D** — decision layer | Threshold with stated cost of errors |
| 128 | **Project D** — eval script | End-to-end scored |
| 129 | **Project D** — Docker | Image runs |
| 130 | **Project D** — GitHub Actions | Tests run on every push |
| 131 | **Project D** — README | Architecture diagram |
| 132 | **Project D** — write-up | 800 words: what it does and what broke |
| 133 | **REST** | — |
| 134 | Harden the strongest project | Fix the three weakest points |
| 135 | Case study | One page, problem → build → result |
| 136 | ML system design: batch vs real-time | Written comparison |
| 137 | Training/serving skew, feature pipelines | Written notes + example |
| 138 | Monitoring, drift, retraining | Written notes |
| 139 | Portfolio polish | Pin repos, clean READMEs, live links |
| 140 | **REST** | — |

---

## Phase 6 — Convert (Days 141–168)

| Day | Topic | Build |
|---|---|---|
| 141 | DSA sprint: arrays, strings, hashmaps | 2 problems |
| 142 | DSA sprint: two pointers | 2 problems |
| 143 | DSA sprint: stacks, queues | 2 problems |
| 144 | DSA sprint: trees, recursion | 2 problems |
| 145 | ML theory: overfitting, bias–variance, metrics | 30-question recall |
| 146 | ML theory: leakage, regularisation, CV | Whiteboard explanations |
| 147 | **REST** | — |
| 148 | Applications: 20 | Target list of seed/Series A startups |
| 149 | Applications: 20 | Tailored message per application |
| 150 | Mock interview 1 | Record yourself, watch it back |
| 151 | Applications: 20 | — |
| 152 | Mock interview 2 | DSA under time pressure |
| 153 | Applications: 20 | — |
| 154 | **REST** | — |
| 155 | Referrals: 10 messages | Ask for one intro each |
| 156 | Applications: 20 | — |
| 157 | Mock interview 3 | Project deep-dive, 20 minutes |
| 158 | Applications: 20 | — |
| 159 | Follow-ups | Every unanswered thread, one nudge |
| 160 | Applications: 20 | — |
| 161 | **REST** | — |
| 162 | Final portfolio pass | Everything runs from a clean clone |
| 163 | Applications: 20 | — |
| 164 | Interview prep: system design | Two scenarios out loud |
| 165 | Applications: 20 | — |
| 166 | Follow-ups + referrals | — |
| 167 | Month 6 review | What worked, what didn't, next 6 months |
| 168 | **REST** | — |

---

## Maths by week

| Weeks | Topic |
|---|---|
| 2–4 | algebra, functions, graphs, logs, exponents |
| 5–8 | vectors, matrices, transformations, determinants |
| 9–12 | eigenvalues, change of basis, SVD intuition, probability basics |
| 13–16 | limits, derivatives, chain rule, gradients |
| 17–20 | distributions, Bayes, expectation, variance, MLE intuition |
| 21–24 | derive logistic loss and the GD update by hand |

## DSA by week

| Weeks | Pattern |
|---|---|
| 2–3 | arrays, strings, hashmaps |
| 4–5 | two pointers, sliding window |
| 6–7 | stacks, queues, linked lists |
| 8–9 | recursion, trees |
| 10–11 | sorting, binary search |
| 12–13 | graph BFS/DFS |
| 14–17 | dynamic programming basics |
| 18–24 | mixed revision, 2 problems a day in Phase 6 |
