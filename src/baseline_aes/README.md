# 🔐 Part 1 — AES Baseline Implementation

**Owner:** Oshini

---

## 🎯 Goal

Build **AES-128 from scratch** (no libraries).

This is the **reference implementation** used for comparison.

---

## 📌 What You Must Do

* Implement full AES encryption & decryption
* Use standard AES S-Box
* Pass NIST test vector

---

## 📂 Structure

```
baseline_aes/
├── aes_tables.py
├── aes_utils.py
├── aes_baseline.py
```

---

## ✅ Requirements

✔ Key size = 16 bytes
✔ Block size = 16 bytes
✔ Correct encryption output

---

## 🧪 Test

Run:

```bash
python aes_baseline.py
```

Expected:

```
PASS
```

---

## 🔗 Interface

```python
cipher = AESBaseline(key)
cipher.encrypt(plaintext)
cipher.decrypt(ciphertext)
```

---

## ⚠️ Important

* Do NOT change function names
* Other parts depend on your code

---

## 🧠 Tip

If this works → whole project works
If this breaks → everything breaks
