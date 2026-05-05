# 🌪️ Part 2 — Chaos S-Box Generator

**Owner:** Theenuka

---

## 🎯 Goal

Generate a **dynamic AES S-Box using chaos theory**

---

## 🧠 Core Idea

We use the logistic map:

```text
x(n+1) = r * x(n) * (1 - x(n))
```

👉 Small change in key → huge change in output

---

## ⚙️ Steps

1. Convert key → initial value (x₀)
2. Run logistic map
3. Generate 256 values
4. Convert to permutation (S-Box)

---

## 📂 Structure

```
chaos_sbox/
├── chaos_sbox.py
├── bijection_check.py
```

---

## ✅ Requirements

✔ Must produce 256 unique values
✔ Must be deterministic
✔ Must depend on key

---

## 🧪 Test

```bash
python chaos_sbox.py
```

---

## ✔ Expected Behavior

* Same key → same S-Box
* Different key → different S-Box

---

## 🔗 Interface

```python
sbox = generate_sbox(key)
inv  = generate_inv_sbox(sbox)
```

---

## ⚠️ Important

If S-Box is not a permutation → AES will break
