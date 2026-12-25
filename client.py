import sys
from blockchain import (
    CHAIN_FILE,
    load_chain,
    add_record,
    mine_block,
    verify_chain,
    get_merkle_proof,
    verify_merkle_proof,
)


def auto_print_menu(miner_name, author_name, blocks_count): # auto
    print("\n=== My Blockchain ===") # auto
    print(f"Miner: {miner_name}") # auto
    print(f"author: {author_name}") # auto
    print(f"file: {CHAIN_FILE}") # auto
    print("interface: automatic")  # auto
    print(f"blocks: {blocks_count}") # auto
    print("1. Add a record") # auto
    print("2. Show waiting records") # auto
    print("3. Mine") # auto
    print("4. Verify") # auto
    print("5. Show blocks and block details") # auto
    print("6. Check a record with a Merkle proof") # auto
    print("0. Exit") # auto


def main():
    if len(sys.argv) > 1:
        miner_name = sys.argv[1]
    else:
        miner_name = input("Enter miner name (e.g. Miner1): ").strip() or "Miner1"

    author_name = "Zhanserik Abilgali"

    while True:
        data = load_chain(CHAIN_FILE)
        auto_print_menu(miner_name, author_name, len(data["chain"])) # auto
        choice = input("Choose an option: ").strip()

        if choice == "1":
            record = input("Enter record (e.g. Alice -> Bob: 30): ").strip()
            if record:
                add_record(record, CHAIN_FILE)
                print("Record added.")
            else:
                print("Empty record ignored.")

        elif choice == "2":
            data = load_chain(CHAIN_FILE)
            pending = data["pending"]
            if not pending:
                print("No waiting records.")
            else:
                print("Waiting records:")
                for i, r in enumerate(pending):
                    print(f"  {i}: {r}")

        elif choice == "3":
            block = mine_block(miner_name, CHAIN_FILE)
            print("\nBlock mined!")
            print(f"  Block number: {block['header']['index']}")
            print(f"  Records:      {len(block['records'])}")
            print(f"  Merkle root:  {block['header']['merkle_root']}")
            print(f"  Nonce:        {block['header']['nonce']}")
            print(f"  Hash:         {block['hash']}")

        elif choice == "4":
            is_valid, message = verify_chain(CHAIN_FILE)
            print(f"\nVerify result: {message}")

        elif choice == "5":
            data = load_chain(CHAIN_FILE)
            for b in data["chain"]:
                h = b["header"]
                print(f"\n--- Block {h['index']} ---") # auto
                print(f"  Timestamp:   {h['timestamp']}") # auto
                print(f"  Miner:       {h['miner']}") # auto
                print(f"  Prev hash:   {h['prev_hash']}") # auto
                print(f"  Merkle root: {h['merkle_root']}") # auto
                print(f"  Nonce:       {h['nonce']}") # auto
                print(f"  Hash:        {b['hash']}") # auto
                print("  Records:") # auto
                for idx, rec in enumerate(b["records"]): # auto
                    print(f"    [{idx}] {rec}") # auto

        elif choice == "6":
            data = load_chain(CHAIN_FILE)
            try:
                b_idx = int(input("Enter block number: ").strip())
                if b_idx < 0 or b_idx >= len(data["chain"]):
                    print("Invalid block number.")
                    continue
                block = data["chain"][b_idx]
                print(f"Records in Block {b_idx}:")
                for idx, rec in enumerate(block["records"]):
                    print(f"  [{idx}] {rec}")
                r_idx = int(input("Enter record index to check: ").strip())
                if r_idx < 0 or r_idx >= len(block["records"]):
                    print("Invalid record index.")
                    continue
                record = block["records"][r_idx]
                root = block["header"]["merkle_root"]
                proof = get_merkle_proof(block["records"], r_idx)
                is_ok = verify_merkle_proof(record, proof, root)
                print(f"\nRecord: {record}")
                print(f"Proof steps: {len(proof)}")
                print(f"Merkle proof valid: {is_ok}")
            except ValueError:
                print("Please enter a valid integer.")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()