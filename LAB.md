# 01  -  Classical cryptanalysis: Caesar frequency & Vigenere stretch

**Level:** Easy · **Time:** 40 minutes

Use `tools/classic_crypto.py --file samples/ciphertext.txt --freq --try 3` (or build a letter frequency count manually) to break `samples/ciphertext.txt`. Then compare monoalphabetic Caesar frequency preservation with `samples/vigenere-bonus.txt` (encrypted with key `EPOCH`).

## Part 1: Hands-On Tasks (Submit on EZ Learn)

*The numbered questions for this lab are on its EZ Learn lab page (learn.epochzero.net/games/lab). Work from the files in this folder and type your answers there.*

## Part 2: Classroom Comparison
Explain why a 26-shift monoalphabetic substitution leaves English `'E'` exposed while modern authenticated ciphers (`AES-GCM`, `ChaCha20-Poly1305`) produce indistinguishable ciphertext distributions.
