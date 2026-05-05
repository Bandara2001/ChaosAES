# 🔗 Part 3 — Integration (Chaos AES)

**Owner:** Rashmika

---

## 🎯 Goal

Combine:

* AES baseline
* Chaos S-Box

👉 Create **modified AES**

---

## 🔥 Key Change

Replace:

```text
Static S-Box → Dynamic S-Box
```

---

## 📂 Structure

```
integration/
├── aes_chaos.py
├── benchmark.py
├── run_demo.py
```

---

## ⚙️ How It Works

```text
Key → Chaos S-Box → AES Encryption
```

---

## 🧪 Test

```bash
python aes_chaos.py
```

---

## ✔ Expected Results

* Ciphertext ≠ baseline AES
* Decryption works
* Deterministic output

---

## 📊 Benchmark

```bash
python run_demo.py
```

Shows:

* Speed comparison
* Overhead

---

## ⚠️ Important

Only change SubBytes step
Everything else stays same

---

## 🧠 Tip

If encryption works but decryption fails → issue in inverse S-Box
