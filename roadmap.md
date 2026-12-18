# Roadmap v2 — paid AI/ML internship, fundamentals-first

**Profile:** second-year, online degree at IIT Guwahati. Python up to dictionaries. No maths. 7 hrs/day. **Six months of runway — money is not urgent.** Goal: a paid AI/ML internship, but built on a foundation that lasts a decade rather than a portfolio that gets you the first offer.

**What changed from v1:** the tutoring and freelance track is dropped. That frees roughly 90 minutes a day, which goes into real maths and into building things from scratch instead of calling libraries. The internship target moves from month 4 to month 6–8, deliberately.

---

## 0. The failure mode to avoid

The most common way this version fails is not laziness — it is spending six months *preparing* and never shipping. Maths feels productive, so it expands to fill the day, and by month 5 you have notes and no repository.

The rule that prevents it: **every phase ends in a deployed artifact.** No exceptions. If a phase produced nothing public, the phase did not happen.

## 1. Decide the destination

"Best career in AI/ML" splits into two jobs with different requirements.

| | ML Engineer | ML Researcher |
|---|---|---|
| What gets you in | shipped systems, clean code, deployed models | publications, maths depth, a supervisor who knows you |
| Maths needed | solid but applied | research-level, proof-fluent |
| Credentials | portfolio + degree | master's/PhD almost always |
| First job | startup or product team | lab, RA, then PhD |
| Realistic for you now | yes | not with an online BSc alone |

**Target locked: ML Engineer.** The maths still gets done properly — it keeps research open later — but the differentiator is not maths depth. It is whether your work runs, is tested, and can be picked up by someone else.

## 1b. The engineering spine

This is the part that makes it an ML *engineer* plan rather than an ML *student* plan. Four requirements, applied from Project B onward:

1. **Tested** — pytest covering data loading, feature functions and the prediction path. Three tests minimum.
2. **Typed and linted** — type hints on public functions, `ruff` clean.
3. **Packaged** — `src/` layout, `requirements.txt`, and a README a stranger can run end to end.
4. **Served** — a FastAPI endpoint or Streamlit app, then a Dockerfile. A model that only runs inside your notebook is not a deliverable.

Interview take-homes for ML engineer roles are usually exactly this: *here is a dataset and a messy notebook, turn it into a service.* Practise the shape before you are asked.

## 2. The tradeoff you are making

| | Employability-optimized (v1) | Fundamentals-optimized (v2) |
|---|---|---|
| First offer | month 4–5 | month 6–8 |
| Maths | 40 min/day, minimum viable | 1h 30m/day, ~200 hours |
| ML | call sklearn | implement, then compare to sklearn |
| Deep learning | skipped | from scratch, then PyTorch |
| Portfolio | 3 shallow projects | 4 deep projects with write-ups |
| Risk | stalls at "can call an API" | stalls in theory with nothing public |

You chose the right column given your runway. The risk column on the right is managed by rule 0.

## 3. Daily template

6 days a week, 6h 15m of deliberate work, leaving room for coursework.

| Block | Time | What |
|---|---|---|
| 1 | 1h 30m | Maths |
| 2 | 2h 00m | Today's coding / ML topic — type every line |
| 3 | 30m | SQL (months 1–3 only) |
| 4 | 45m | DSA — one problem, attempted before searching |
| 5 | 1h 15m | Project (from week 5) |
| 6 | 15m | Commit, log what broke, update README |

One full rest day. If exams hit, cut block 5 first, never block 1.

**While you are still in Phase 1, the operative version is lighter:** 60m learn, 90m build, 40m extra practice, 40m maths, 25m DSA, 15m push — about 4h 30m. The heavy template above starts once projects begin.

**Cadence rule:** if you miss a day, the day number does not advance and you do not skip the content. A missed day is a missed day, not a compressed one. Seven sessions in twenty-two days is the failure mode this plan does not survive.

## 4. Maths plan — about 200 hours

| Weeks | Topic | Resource |
|---|---|---|
| 1–4 | algebra, functions, graphs, logs, exponents | Khan: Algebra 2, Precalculus |
| 5–8 | vectors, matrices, linear transformations, determinants | 3B1B Essence of Linear Algebra + Khan exercises |
| 9–12 | eigenvalues, change of basis, SVD intuition, probability basics | 3B1B ch 13–16, then Khan Statistics |
| 13–16 | limits, derivatives, chain rule, partial derivatives, gradients | 3B1B Essence of Calculus + Khan Calculus 1 |
| 17–20 | distributions, Bayes, expectation, variance, MLE intuition | StatQuest + Khan |
| 21–24 | applied review: derive logistic loss and the gradient-descent update by hand | Mathematics for Machine Learning (free PDF) as reference |

Rules: video in 15-minute chunks, then problems by hand on paper. If you cannot do it without the video, you have not learned it yet.

**The hour count scales with whichever template you run.** Phase 1 runs maths at 40 minutes, which is about 16 hours across those four weeks. The 90-minute block from Phase 2 onward is what gets you near 200 hours. Keep the short block throughout and expect closer to 120 — enough to follow ML, not enough to be comfortable deriving it. Re-decide at the end of Phase 1, not now.

## 5. The 24 weeks

### Phase 1 — Weeks 1–4: Python, properly

Files, exceptions, OOP, modules, venv, pip, JSON, `requests`, pytest basics, git branching. DSA: arrays, strings, dicts, hashing, Big-O intuition. SQL: SELECT, WHERE, GROUP BY, JOIN.

**Output:** five programs plus one CLI tool with file I/O, error handling and three tests.

**SQL is done when** you can write a two-table join with `GROUP BY` and `HAVING` without looking anything up. After that it is 15 minutes a week of maintenance, not a daily block. Do not let it become a 40-hour course.

### Phase 2 — Weeks 5–8: NumPy, Pandas, plotting

NumPy: arrays, dtype, shape, indexing, slicing, axis, broadcasting, vectorisation. Pandas: indexing, filtering, groupby, merge, pivot, missing data, dtypes. Plotting: two sessions only (see section 6).

**Output:** Project A — an EDA report on a real dataset. Cleaned data, seven plots, a Streamlit app, and 300 words of written findings. The writing is the point; anyone can produce charts.

### Phase 3 — Weeks 9–12: classical ML from scratch

Implement in NumPy: linear regression (closed form and gradient descent), logistic regression, kNN, metrics (precision, recall, F1, ROC-AUC), train/validation/test split, k-fold cross-validation. Then reproduce each in sklearn and check your numbers match.

**Output:** Project B — end-to-end tabular model. From-scratch version beside the sklearn version, a comparison table, error analysis, and a README that explains every decision. Tested with pytest, typed, and served through a FastAPI `/predict` endpoint. This is the project you will be asked about.

### Phase 4 — Weeks 13–16: deep learning

Derive backpropagation on paper, then implement a two-layer MLP in NumPy with a manual backward pass. Then PyTorch: tensors, autograd, `nn.Module`, `DataLoader`, training loop, overfitting controls.

**Output:** Project C — a small network on a real dataset, compared against your Project B baseline, with learning curves and an error analysis.

### Phase 5 — Weeks 17–20: attention and applied systems

Implement scaled dot-product attention in PyTorch. Now read "Attention Is All You Need" properly — it will make sense. Then LLM APIs, structured output, RAG, tool use, and a basic evaluation harness.

**Output:** Project D — the predict → decide → act system. A real model, explicit decision rules with a stated cost of errors, an LLM writing the action, and an eval script that scores the whole pipeline. Dockerised, with a GitHub Actions workflow that runs the tests on every push.

**Start applying in week 18, not week 21.** Twelve applications a week from Phase 5, against Projects B and C. You will be rejected, and the rejections are the only accurate feedback you will get on what is missing. Waiting until the portfolio is finished means applying with no practice at applying.

### Phase 6 — Weeks 21–24: convert

60–80 DSA problems, 30 ML theory questions, ML system design (batch vs real-time, training/serving skew, feature pipelines, monitoring and drift), three project stories rehearsed aloud. Harden the strongest project, write a case study, deploy it. Applications, referrals, mock interviews. Optional parallel: open-source contributions for GSoC.

## 6. Matplotlib and Seaborn — two days, not a phase

Plotting is a communication skill, not a modelling skill. Interviewers never test it. But a project without plots looks unfinished, and you cannot debug a model without residual plots and learning curves.

So: two 60-minute sessions in weeks 7–8, embedded in Pandas work. Never study it as a subject.

**Session 1 — the object-oriented API.** `fig, ax = plt.subplots(figsize=(8,5))`, then `ax.plot`, `ax.scatter`, `ax.bar`, `ax.hist`, labels, titles, legends, axis limits, `fig.savefig(..., dpi=150, bbox_inches="tight")`. Learn this instead of the pyplot state machine.

**Session 2 — the seven plots that actually matter.**

1. Histogram — distribution, skew, outliers
2. Boxplot — comparing groups
3. Scatter with a fitted line — relationship between two variables
4. Correlation heatmap — `sns.heatmap(df.corr())`
5. Residual plot — is your model systematically wrong
6. Learning curve — train vs validation loss
7. Confusion matrix heatmap, and ROC curve

**Seaborn: 30 minutes.** `histplot`, `boxplot`, `heatmap`, `pairplot`, `set_theme`. It is a convenience layer over matplotlib and nothing more.

**Plotly: 30 minutes.** `px.histogram`, `px.scatter`, `px.line`, then `st.plotly_chart` in Streamlit so demos are interactive.

**Skip entirely:** pyplot state-machine fluency, 3D plots, animation, custom colormaps, styling themes, seaborn grids beyond the four functions above.

## 7. Interview checklist

- 60–80 easy/medium DSA problems
- 20 SQL queries including one window function
- ML theory: overfitting, bias–variance, precision vs recall, leakage, why accuracy misleads, regularisation, cross-validation
- Derive logistic regression's gradient on a whiteboard
- Three project stories, 90 seconds each: problem, build, what broke, what you'd change
- One question to ask them

## 7b. Visibility

- **Posts:** one a week, every week, from now. That is 24 posts over 24 weeks. Format that works at this stage: what I built, what broke, what I changed. You already have two.
- **Connections:** not at week 2. A profile with two posts and no project gets ignored. Start week 6, once Project A is deployed: 5–10 requests a week with a one-line reason for each, about 150 by week 24. Not 15–25 a day — that gets the account restricted and produces almost nothing.
- **The only metric that matters:** conversations that turn into a call. Two a month from month 3.
- **Profile:** headline says what you build, not what you are learning; pin your two best repositories; put the live URL in Featured.

## 7c. DSA in C++

C++ is the language for DSA here. It is accepted in every interview round, and it is the standard for competitive programming and most DSA resources. Python stays the language for everything else: ML, projects, and the daily build. Keep the two separate.

And you have already done DSA without noticing it. `word_counter.py` is a frequency-count problem, the canonical hashmap exercise. `contact_book.py` is a hashmap with O(1) lookup. `sorted(counts.items(), key=lambda x: x[1])` is an O(n log n) sort. The concepts are done. The new work is writing them in C++ syntax.

**The C++ toolkit.** Learn these before writing your own versions:

| Need | Use | Cost |
|---|---|---|
| dynamic array | `vector` | O(1) amortised push_back |
| lookup by key | `unordered_map` | O(1) average |
| membership test | `unordered_set` | O(1) average |
| ordered keys | `map` / `set` | O(log n) |
| add/remove at both ends | `deque` | O(1) |
| stack / queue | `stack`, `queue` | O(1) |
| smallest or largest k | `priority_queue` | O(n log k) |
| sorting | `sort(v.begin(), v.end(), cmp)` | O(n log n) |
| counting | `unordered_map<int,int>` | O(n) |
| pairs | `pair`, structured bindings | O(1) |

**Language basics to learn inside the DSA block (not a separate course):** `#include <bits/stdc++.h>`, `vector`, references (`&`), `auto`, range-based `for`, `string`, lambdas for `sort`, and fast I/O (`ios::sync_with_stdio(false)`). Expect about the first week to be slower than Python. That is normal.

**Schedule: 16 weeks, one problem a day, 25 minutes.**

| Weeks | Pattern | Count |
|---|---|---|
| 1–2 | arrays, strings, hashmaps | 20 |
| 3–4 | two pointers, sliding window | 15 |
| 5–6 | stacks, queues, linked lists | 15 |
| 7–8 | recursion, trees | 15 |
| 9–10 | sorting, binary search | 10 |
| 11–12 | graph BFS/DFS | 10 |
| 13–16 | dynamic programming basics | 15 |

**Rules:** 20 minutes attempting, 10 minutes reading the optimal solution, then re-solve it from memory the next day. Never more than 45 minutes in a day. Skip hards. Do not buy a course. Work through NeetCode 150 in order: it is free, curated, and has C++ solutions. Compile locally with `g++ -std=c++17 -O2` and keep one `.cpp` file per problem in a `dsa/` folder, committed daily.

**Where it actually appears in ML work:** deduplicating rows (set vs list), joining features (map), group-by aggregation (map of vectors), percentile and AUC computation (sorting), sampling without repeats (set), dependency ordering and graph traversal (BFS/DFS), and knowing why an O(n²) loop over a million rows will not finish. You will meet these ideas in Python at work, but the thinking is identical.

## 8. Weekly scorecard

| Metric | Target |
|---|---|
| Commits | 6+ |
| DSA problems | 10–15 |
| Maths hours | 4–9, depending on the template |
| Project progress | something that runs, every week |
| Public artifact | 1 per phase, minimum |

## 9. Cut list

- Kaggle competitions and rankings
- Paid courses and certificates
- Agent frameworks before plain API calls
- LeetCode hard
- Tutorial clones
- Any unpaid internship longer than two weeks
- Styling and dashboard polish before the model works

## 10. Current position

Day 8 is finished: files, word frequency counter, contact book, 3B1B linear algebra chapter 1. The next session is **Day 9 — CSV files**: read `scores.csv` with `DictReader`, build `csv_stats.py` producing `summary.csv` with per-subject average/min/max, extra practice on `toppers.csv`, LA chapter 2, and Two Sum.

State lives in `progress.md`, updated at the end of every day and pasted at the start of the next session. History lives in `daily_log.md`. This file is the plan; those two are the position.

## 11. Competitive reality check

This plan makes you competitive on **skill**. It does not make you likely, because skill is not the binding constraint in the current market.

Here is what actually happens when a 10–50 person Indian AI startup looks at an intern application: they open the GitHub, try to run one repo for five minutes, and check whether anyone they trust knows you. That is the whole screen. Nobody reads a certificate.

Four things move the needle more than another course:

1. **One project with a real user.** Five classmates actually using your attendance or marks tool beats a thousand views on a notebook. You cannot fake this one, and almost no student has it.
2. **One merged pull request in a real repository.** It is the only cheap credential that proves you can work inside someone else's codebase, and it doubles as the open-source line on a résumé.
3. **Three to five technical posts that show reasoning, not progress.** "Why my CSV parser broke on 10% of rows, and what I changed" outperforms "Day 9 complete" every time.
4. **Twenty applications a week from week 18**, aimed at seed and Series A startups rather than the big names. Big companies hire through campus pipelines you do not have.

Without those four, four good projects still lose to a candidate with two mediocre ones and a referral.

**Honest odds, executing all of it:** competitive for startup internships by month 6–8, and a paid offer somewhere in months 6–12. If the visibility half slips, the timeline roughly doubles — not because the skill is worse, but because nobody can hire a person they have never seen.

The plan is now as practical as a document can be made. The remaining variable is you.
