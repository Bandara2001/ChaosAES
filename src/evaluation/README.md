# 📊 Part 4 — Evaluation & Analysis

**Owner:** Avishna

---

## 🎯 Goal

Measure **how good the S-Box is**

---

## 📊 Metrics

| Metric                  | Meaning           |
| ----------------------- | ----------------- |
| Nonlinearity            | Randomness        |
| SAC                     | Bit sensitivity   |
| BIC                     | Bit independence  |
| Differential Uniformity | Attack resistance |

---

## 📂 Structure

```
evaluation/
├── metrics.py
├── evaluate.py
├── plot_results.py
```

---

## 🧪 Run

```bash
python evaluate.py
python plot_results.py
```

---

## 📈 Output

* CSV results
* JSON data
* Graphs

---

## 🔍 What You Analyze

Compare:

```
Static AES vs Chaos AES
```

---

## 📊 Expected Insight

* Chaos S-Box = more dynamic
* AES S-Box = more optimized

---

## ⚠️ Honest Conclusion

Chaos S-Box may NOT beat AES in all metrics
👉 That’s okay — explain WHY

---

## 🧠 Tip

Your job is NOT to prove it’s better
Your job is to **analyze truthfully**
