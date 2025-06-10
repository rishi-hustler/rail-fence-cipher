# Rail Fence Cipher

## Overview

This project implements a **menu-driven Rail Fence Cipher** using Python.
The Rail Fence Cipher is a classical **transposition cipher** that rearranges the characters of the plaintext in a zig-zag pattern across multiple rails.

This project helps in understanding basic transposition techniques used in early cryptography.

---

## Objectives

* Understand transposition-based encryption
* Learn zig-zag pattern encryption
* Implement encryption and decryption algorithms
* Practice menu-driven and modular Python programming
* Analyze weaknesses of classical ciphers

---

## Features

* Encrypt plaintext using Rail Fence Cipher
* Decrypt ciphertext using Rail Fence Cipher
* Key-based encryption using number of rails
* Menu-driven command-line interface
* Input validation for rail count

---

## Technologies Used

* Programming Language: Python 3
* No external libraries required


---

## How Rail Fence Cipher Works

1. Write the plaintext characters in a zig-zag pattern across multiple rails
2. Change direction when the top or bottom rail is reached
3. Read the characters row by row to produce the ciphertext
4. Reverse the process during decryption using the same number of rails

---

## How to Run the Program

### Step 1: Verify Python Installation

```
python --version
```

### Step 2: Run the Program

```
python rail_fence_cipher.py
```

---

## Menu Options Explained

1. **Encrypt text**
   Encrypts plaintext using a specified number of rails.

2. **Decrypt text**
   Decrypts ciphertext using the same number of rails.

3. **Exit**
   Safely terminates the program.

---

## Example

Plaintext:

```
WE ARE DISCOVERED
```

Rails:

```
3
```

Ciphertext:

```
WECRLTEERDSOEEFEAOCAIVDEN
```

---

## Security Analysis

* Rail Fence Cipher is a **symmetric key cipher**
* Preserves character frequency
* Vulnerable to brute-force and pattern analysis
* Not suitable for secure communication

---

## Limitations

* Very small key space
* Ineffective against modern cryptanalysis
* Educational use only


