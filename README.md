# Blockchain Technologies 1: Assignment 1

Simple Bitcoin-style blockchain implemented in Python with a custom SHA-256 hash function, Merkle tree, Proof of Work mining, verification, and a console client.

> **Warning:** This is a learning project only. It is simplified and has not been audited. Never use it for real data or real money.

## Project Structure
- `my_hash.py` — custom SHA-256 implementation from scratch (no crypto libraries).
- `blockchain.py` — Merkle tree, Merkle proof, block structure, JSON storage (`chain.json`), PoW mining (`00`), and chain verification.
- `client.py` — console client supporting multiple concurrent instances using the same `chain.json` file.
- `tests.py` — unit tests for hash, Merkle tree, mining, and verification.
- `PROMPTS.md` — log of prompts used during development.

## Hash Algorithm
Chosen algorithm: **SHA-256** (implemented from scratch using bitwise operations and standard FIPS 180-4 constants).

## How to Run
Run the console client in one or more terminal windows:
```bash
python3 client.py Miner1
python3 client.py Miner2
