import json
import os
from datetime import datetime
from my_hash import sha256

CHAIN_FILE = "chain.json"

#Task 2 Zhanserik Abigali
def merkle_root(records):
    if not records:
        return sha256("")

    level = [sha256(r) for r in records]

    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1]) # synthetic

        next_level = []
        for i in range(0, len(level), 2):
            combined = level[i] + level[i + 1] # synthetic
            next_level.append(sha256(combined))

        level = next_level

    return level[0]


def get_merkle_proof(records, index):
    if not records or index < 0 or index >= len(records):
        raise ValueError("Invalid index or the list is empty")

    proof = []
    level = [sha256(r) for r in records]
    idx = index

    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])

        if idx % 2 == 0:
            proof.append(("right", level[idx + 1])) # synthetic
        else:
            proof.append(("left", level[idx - 1])) # synthetic

        next_level = []
        for i in range(0, len(level), 2):
            next_level.append(sha256(level[i] + level[i + 1]))

        level = next_level
        idx //= 2

    return proof


def verify_merkle_proof(record, proof, root):
    current_hash = sha256(record)
    for position, sibling_hash in proof:
        if position == "right":
            current_hash = sha256(current_hash + sibling_hash) # synthetic
        else:
            current_hash = sha256(sibling_hash + current_hash) # synthetic
    return current_hash == root

#Tasks 3 and 4 Zhanserik Abilgali
def compute_block_hash(header):
    header_str = json.dumps(header, sort_keys=True) # synthetic
    return sha256(header_str)


def create_genesis_block():
    records = ["Genesis block: Blockchain assignment 1"]
    header = {
        "index": 0,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "prev_hash": "0" * 64,
        "merkle_root": merkle_root(records),
        "miner": "system",
        "nonce": 0,
    }
    return {
        "header": header,
        "hash": compute_block_hash(header),
        "records": records,
    }


def load_chain(filename=CHAIN_FILE):
    if not os.path.exists(filename):
        data = {
            "chain": [create_genesis_block()],
            "pending": [],
        }
        save_chain(data, filename)
        return data
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def save_chain(data, filename=CHAIN_FILE):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def add_record(record_text, filename=CHAIN_FILE):
    data = load_chain(filename)
    data["pending"].append(record_text)
    save_chain(data, filename)


def mine_block(miner_name, filename=CHAIN_FILE):
    data = load_chain(filename)
    reward_record = f"reward -> {miner_name}: 50"
    records = [reward_record] + data["pending"]

    prev_block = data["chain"][-1]
    m_root = merkle_root(records)

    nonce = 0
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    while True:
        header = {
            "index": len(data["chain"]),
            "timestamp": timestamp,
            "prev_hash": prev_block["hash"],
            "merkle_root": m_root,
            "miner": miner_name,
            "nonce": nonce,
        }
        block_hash = compute_block_hash(header)
        if block_hash.startswith("00"):
            break
        nonce += 1

    new_block = {
        "header": header,
        "hash": block_hash,
        "records": records,
    }
    data["chain"].append(new_block)
    data["pending"] = []
    save_chain(data, filename)
    return new_block

#Task 5 Zhanserik Abilgali
def verify_chain(filename=CHAIN_FILE):
    data = load_chain(filename)
    chain = data["chain"]

    if not chain:
        return False, "Blockchain is empty"

    for i, block in enumerate(chain):
        header = block["header"]
        records = block["records"]

        if header["index"] != i:
            return False, f"Block {i}: wrong index (expected {i}, got {header['index']})"

        if i > 0:
            prev_block = chain[i - 1]
            if header["prev_hash"] != prev_block["hash"]:
                return False, f"Block {i}: wrong previous hash"

        expected_merkle = merkle_root(records)
        if header["merkle_root"] != expected_merkle:
            return False, f"Block {i}: wrong Merkle root"

        recalculated_hash = compute_block_hash(header)
        if block["hash"] != recalculated_hash:
            return False, f"Block {i}: wrong block hash"

        if i > 0 and not block["hash"].startswith("00"):
            return False, f"Block {i}: hash does not start with 00"

    return True, "Blockchain is valid"

if __name__ == "__main__":
    print("ab: ", merkle_root(["a", "b"]))
    print("abc:", merkle_root(["a", "b", "c"]))

    txs = ["a", "b", "c"]
    root = merkle_root(txs)
    proof = get_merkle_proof(txs, 1)
    print("Proof valid ('b'):", verify_merkle_proof("b", proof, root))
    print("Proof valid ('x'):", verify_merkle_proof("x", proof, root))

    add_record("Alice -> Bob: 30")
    mined = mine_block("Miner1")
    print("Mined block:", mined["header"]["index"])
    print("Records:", len(mined["records"]))
    print("Merkle root:", mined["header"]["merkle_root"])
    print("Nonce:", mined["header"]["nonce"])
    print("Hash:", mined["hash"])

    is_valid, msg = verify_chain()
    print("Verify:", msg)