# 🚀 ChaosAES

### Chaos-Driven Dynamic S-Box for AES

> EC6204 Information Security Mini Project
> University of Ruhuna — Faculty of Engineering

---

## 🔍 Overview

This project explores a key idea:

👉 Can we make AES stronger by replacing its fixed S-Box with a **dynamic, chaos-generated S-Box**?

We use the **logistic map (chaotic function)** seeded by the encryption key to generate a new S-Box for every session.

---

## ⚙️ Core Concept

```text
AES Key → Logistic Map → Dynamic S-Box → Modified AES Encryption
```

✔ Same key → same S-Box
✔ Different key → completely different S-Box

---

## 🧠 Why This Matters

* Removes predictability of static S-Box
* Increases key dependency
* Harder for attackers to precompute attacks

---

## 👥 Team

| Name     | Role                        |
| -------- | --------------------------- |
| Oshini   | AES Baseline Implementation |
| Theenuka | Chaos S-Box Generator       |
| Rashmika | Integration                 |
| Avishna  | Evaluation & Analysis       |

---

## 📁 Project Structure

```
ChaosAES/
│
├── src/
│   ├── baseline_aes/
│   ├── chaos_sbox/
│   ├── integration/
│   └── evaluation/
│
├── tests/
├── results/
├── docs/
└── README.md
```

---

## ⚡ Quick Setup

```bash
git clone https://github.com/YOUR_USERNAME/ChaosAES.git
cd ChaosAES
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## ▶️ Run Order

```bash
python src/baseline_aes/aes_baseline.py
python src/chaos_sbox/chaos_sbox.py
python src/integration/aes_chaos.py
python src/evaluation/evaluate.py
```

---

## 📊 Metrics Used

| Metric                  | Goal             |
| ----------------------- | ---------------- |
| Nonlinearity            | Higher is better |
| SAC                     | ≈ 0.5            |
| BIC                     | ≈ 0.5            |
| Differential Uniformity | Lower is better  |
| Throughput              | Minimal slowdown |

---

## 🧪 Research Goal

👉 Compare **standard AES vs ChaosAES** and evaluate:

* Security improvement
* Statistical randomness
* Performance trade-offs

---

## 📅 Timeline

| Week | Task        |
| ---- | ----------- |
| 1    | Parts 1 & 2 |
| 2    | Integration |
| 3    | Evaluation  |
| 4    | Report      |

---

## 📚 References

* NIST FIPS 197 (AES Standard)
* Logistic Map Theory (Chaos)
* S-Box Design (Cryptography)

---

## ✨ Final Note

This is a **research experiment**, not a production replacement for AES.


## 🌿 Branching & Workflow Guide

To ensure smooth collaboration, this project follows a **structured Git branching strategy**.

---

### 🔀 Branch Structure

```text
main            → Final stable version (DO NOT work directly)
dev             → Integration branch (all completed work merges here first)

part1/oshini    → AES Baseline
part2/theenuka  → Chaos S-Box
part3/rashmika  → Integration
part4/avishna   → Evaluation
```

---

### 👩‍💻 How Each Member Works

Each team member must **only work on their own branch**.

#### ✅ Switch to your branch

```bash
git checkout part1/oshini
```

---

### 🔄 Daily Workflow

#### 1. Get latest updates from team

```bash
git fetch origin
git merge origin/dev
```

---

#### 2. Do your work (coding / README updates)

---

#### 3. Save your progress

```bash
git add .
git commit -m "Describe your changes clearly"
git push origin part1/oshini
```

---

### 🚀 When Your Part is Ready

1. Go to GitHub
2. Click **"Pull Requests" → "New Pull Request"**
3. Set:

   * **Base branch:** `dev`
   * **Compare branch:** your branch (e.g., `part1/oshini`)
4. Add title & description
5. Request a teammate to review
6. Click **Merge**

---

### 🔗 Integration Flow

```text
Your Branch → dev → main
```

* All features merge into **dev first**
* Final tested version goes to **main**

---

### ⚠️ Important Rules

* ❌ Never push directly to `main`
* ❌ Do not modify other members’ branches
* ❌ Always pull latest changes before working
* ✅ Commit frequently with clear messages
* ✅ Test your code before pushing

---

### 🧠 Best Practices

* Use meaningful commit messages:

  ```text
  "Implemented AES SubBytes function"
  "Fixed S-Box generation bug"
  ```
* Keep commits small and focused
* Sync with `dev` daily to avoid conflicts

---

### 💡 Summary

```text
Work on your branch → Push → Pull Request → Merge to dev
```

---

Following this workflow ensures:
✔ No conflicts
✔ Clean code integration
✔ Easy tracking of contributions
