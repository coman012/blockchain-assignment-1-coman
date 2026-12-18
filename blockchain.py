from my_hash import sha256


def merkle_root(records):
    if not records:
        return sha256("")

    level = [sha256(r) for r in records]

    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])

        next_level = []
        for i in range(0, len(level), 2):
            combined = level[i] + level[i + 1]
            next_level.append(sha256(combined))

        level = next_level

    return level[0]


def get_merkle_proof(records, index):
    if not records or index < 0 or index >= len(records):
        raise ValueError("Индекс дұрыс емес немесе тізім бос")

    proof = []
    level = [sha256(r) for r in records]
    idx = index

    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])

        if idx % 2 == 0:
            proof.append(("right", level[idx + 1]))
        else:
            proof.append(("left", level[idx - 1]))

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
            current_hash = sha256(current_hash + sibling_hash)
        else:
            current_hash = sha256(sibling_hash + current_hash)
    return current_hash == root


if __name__ == "__main__":
    print("ab: ", merkle_root(["a", "b"]))
    print("abc:", merkle_root(["a", "b", "c"]))

    txs = ["a", "b", "c"]
    root = merkle_root(txs)
    proof = get_merkle_proof(txs, 1)  # "b" жазбасы
    print("Proof valid ('b'):", verify_merkle_proof("b", proof, root))       # True
    print("Proof valid ('x'):", verify_merkle_proof("x", proof, root))       # False