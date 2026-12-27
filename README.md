<div align="center">

# 🔐 Network and Cyber Security — Lab Assignments

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&pause=1000&color=00C8FF&center=true&vCenter=true&width=600&lines=Network+%26+Cyber+Security+Labs;Caesar+Cipher+%7C+Brute+Force+Attack;NCIT+%7C+7th+Semester+%7C+BECE" alt="Typing SVG" />

---

### 👨‍🎓 Student Information

| Field | Details |
|---|---|
| 👤 **Name** | Shyam Kishor Sah |
| 🎫 **Roll No.** | 231339 |
| 🏫 **College** | Nepal College of Information Technology (NCIT) |
| 📚 **Program** | B.E. Computer Engineering (BECE) |
| 🗓️ **Semester** | 7th Semester |
| 🌅 **Group** | Day |
| 📖 **Subject** | Network and Cyber Security (NCS) |

---

</div>

## 📂 Repository Structure

```
📦 NCS Lab
 ┣ 📁 lab1/
 ┃ ┣ 🐍 lab1.py                              ← Caesar Cipher (Encrypt & Decrypt)
 ┃ ┗ 📄 Lab1_Caesar_Cipher_NCS.pdf           ← Lab Report
 ┣ 📁 lab2/
 ┃ ┣ 🐍 lab2.py                              ← Brute Force Attack (simple)
 ┃ ┣ 🐍 lab2Updated.py                       ← Brute Force with Early Termination
 ┃ ┣ 📄 Lab2_Breaking_Caesar_Cipher_NCS.pdf  ← Lab Report
 ┃ ┗ 📄 Lab2_Caesar_Cipher_Early_Termination_NCS.pdf
 ┗ 📄 README.md
```

---

## 🧪 Lab Overview

```
┌─────────────────────────────────────────────────────────────┐
│                  🔐 CRYPTOGRAPHY LABS                        │
│                                                              │
│   Lab 1 ──────► Caesar Cipher ──────► Encrypt / Decrypt     │
│                                                              │
│   Lab 2 ──────► Brute Force   ──────► Break the Cipher      │
│                   Attack              (all 25 keys)          │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔬 Lab 1 — Caesar Cipher Implementation

> **Practical 2.1** | Symmetric Key Encryption using Caesar Cipher

### 💡 What is Caesar Cipher?

The Caesar Cipher is one of the **oldest and simplest** encryption techniques. Each letter in the plaintext is shifted a fixed number of positions down the alphabet.

```
Plaintext :  A  B  C  D  E  F ...
             ↓  ↓  ↓  ↓  ↓  ↓
Ciphertext:  D  E  F  G  H  I ...   (key = 3)
```

### ⚙️ How It Works

```
╔══════════════════════════════════════════════════════════════╗
║                 CAESAR CIPHER — WORKFLOW                     ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║   ENCRYPTION                                                 ║
║   Plaintext  ──► [ (char - 'a' + key) % 26 ] ──► Ciphertext ║
║                                                              ║
║   DECRYPTION                                                 ║
║   Ciphertext ──► [ (char - 'a' - key) % 26 ] ──► Plaintext  ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

### 🔑 Key Details

| Parameter | Value |
|---|---|
| 🔤 **Plaintext** | `Shyam Kishor Sah` |
| 🗝️ **Key** | `13` *(last two digits of roll no. 39 → 39 % 26 = 13)* |
| 🔒 **Ciphertext** | `Fulnz Xvfube Fnu` |
| ✅ **Verified** | Communication Successful |

### 📋 Sample Output

```
========== SENDER SIDE ==========
Original Plaintext : Shyam Kishor Sah
Secret Key         : 13
Encrypted Ciphertext: Fulnz Xvfube Fnu

========== RECEIVER SIDE ==========
Received Ciphertext : Fulnz Xvfube Fnu
Received Key        : 13
Decrypted Plaintext : Shyam Kishor Sah

✅ Communication Successful!
```

### 🧩 Alphabet Shift Diagram (Key = 13 / ROT-13)

```
Original : A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
Shifted  : N O P Q R S T U V W X Y Z A B C D E F G H I J K L M
```

---

## 🔓 Lab 2 — Breaking the Caesar Cipher (Brute Force Attack)

> **Practical 2.2** | Cryptanalysis using Exhaustive Key Search

### 💡 What is a Brute Force Attack?

Since Caesar Cipher has only **25 possible keys** (1–25), an attacker can try every single key until the meaningful plaintext is recovered — no math, no ML, just exhaustion.

### ⚙️ Attack Workflow

```
╔══════════════════════════════════════════════════════════════╗
║               BRUTE FORCE ATTACK — FLOW                     ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║   Intercepted Ciphertext: "Fulnz Xvfube Fnu"               ║
║                │                                            ║
║                ▼                                            ║
║        ┌───────────────┐                                    ║
║        │  Try Key = 1  │ → "Etmyy Wuerta Emtm" ✗           ║
║        ├───────────────┤                                    ║
║        │  Try Key = 2  │ → "Dslxx Vtdqsz Dlsl" ✗           ║
║        ├───────────────┤                                    ║
║        │      ...      │                                    ║
║        ├───────────────┤                                    ║
║        │  Try Key = 13 │ → "Shyam Kishor Sah"  ✅ FOUND!   ║
║        └───────────────┘                                    ║
║                                                             ║
╚═════════════════════════════════════════════════════════════╝
```

### 📊 Comparison: lab2.py vs lab2Updated.py

| Feature | `lab2.py` | `lab2Updated.py` |
|---|---|---|
| 🔍 **Tries all keys** | ✅ Yes (1–25) | ✅ Yes (1–25) |
| 🛑 **Early termination** | ❌ No | ✅ Yes — stops at correct key |
| 🎯 **Target matching** | ❌ No | ✅ Yes — checks against known plaintext |
| ⚡ **Efficiency** | Always 25 iterations | Stops at key 13 |
| 📢 **Success message** | ❌ No | ✅ Prints "Correct key found!" |

### 📋 Sample Output (Early Termination)

```
Key  1: Etmyy Wuerqd Etm
Key  2: Dslxx Vtdqpc Dsl
Key  3: Crkww Uscpob Crk
...
Key 13: Shyam Kishor Sah
Correct key: 13
Plaintext found: Shyam Kishor Sah
```

---

## 🛡️ Security Analysis

```
┌────────────────────────────────────────────────────────┐
│              CAESAR CIPHER — WEAKNESSES                │
├────────────────────────────────────────────────────────┤
│  🔑  Only 25 possible keys — tiny keyspace            │
│  📊  Vulnerable to frequency analysis                  │
│  💻  Brute-forceable in microseconds                   │
│  🚫  NOT suitable for real-world secure communication  │
└────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────┐
│              CAESAR CIPHER — STRENGTHS                 │
├────────────────────────────────────────────────────────┤
│  📖  Simple and educational                            │
│  🧱  Foundation for modern substitution ciphers       │
│  💡  Good for understanding cryptography basics       │
└────────────────────────────────────────────────────────┘
```

---

## 🏛️ Concepts Covered

| # | 🔖 Concept | 📝 Description |
|---|---|---|
| 1 | 🔐 **Symmetric Encryption** | Same key used for both encrypt & decrypt |
| 2 | 🔄 **Modular Arithmetic** | `(char + key) % 26` wraps around the alphabet |
| 3 | 🗝️ **Key Space** | Total possible keys — only 25 for Caesar |
| 4 | 💥 **Brute Force Attack** | Exhaustively trying every possible key |
| 5 | 🛑 **Early Termination** | Stop the search once the answer is found |
| 6 | 📡 **Secure Communication** | Simulating sender ↔ receiver with shared key |
| 7 | 🔍 **Cryptanalysis** | Science of breaking ciphers |

---

## 🛠️ Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Subject](https://img.shields.io/badge/Subject-Network%20%26%20Cyber%20Security-red?style=for-the-badge&logo=shield&logoColor=white)
![College](https://img.shields.io/badge/College-NCIT-blue?style=for-the-badge&logo=graduation-cap&logoColor=white)
![Semester](https://img.shields.io/badge/Semester-7th-green?style=for-the-badge)

</div>

---

## ▶️ How to Run

### Lab 1 — Caesar Cipher

```bash
cd lab1
python lab1.py
```

### Lab 2 — Brute Force (simple)

```bash
cd lab2
python lab2.py
```

### Lab 2 — Brute Force (with early termination)

```bash
cd lab2
python lab2Updated.py
```

---

## 📈 Lab Progress

| Lab | Topic | Status |
|---|---|---|
| 🔬 Lab 1 | Caesar Cipher — Encrypt & Decrypt | ✅ Completed |
| 🔓 Lab 2 | Breaking Caesar Cipher — Brute Force | ✅ Completed |
| 🔜 Lab 3 | — | 🔄 Upcoming |
| 🔜 Lab 4 | — | 🔄 Upcoming |

---

<div align="center">

---

*📌 This repository contains academic lab work for the **Network and Cyber Security** course at **Nepal College of Information Technology (NCIT)**.*

*🧑‍💻 All implementations are written in **Python** and are for **educational purposes only**.*

---

**© 2026 Shyam Kishor Sah | Roll No. 231339 | NCIT | BECE 7th Sem**

</div>
