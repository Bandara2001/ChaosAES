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
