import os
import unittest
from my_hash import sha256
from blockchain import (
    merkle_root,
    get_merkle_proof,
    verify_merkle_proof,
    add_record,
    mine_block,
    verify_chain,
    load_chain,
    save_chain,
)


class TestBlockchain(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_chain.json"
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_sha256_vectors(self):
        self.assertEqual(
            sha256(""),
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        )
        self.assertEqual(
            sha256("abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_avalanche_effect(self):
        h1 = sha256("hello")
        h2 = sha256("hellp")
        diff_bits = bin(int(h1, 16) ^ int(h2, 16)).count("1")
        self.assertGreater(diff_bits, 80)

    def test_merkle_root_and_proof(self):
        self.assertEqual(
            merkle_root(["a", "b"]),
            "62af5c3cb8da3e4f25061e829ebeea5c7513c54949115b1acc225930a90154da",
        )
        self.assertEqual(
            merkle_root(["a", "b", "c"]),
            "0bdf27bf7ec894ca7cadfe491ec1a3ece840f117989e8c5e9bd7086467bf6c38",
        )
        txs = ["a", "b", "c"]
        root = merkle_root(txs)
        proof = get_merkle_proof(txs, 1)
        self.assertTrue(verify_merkle_proof("b", proof, root))
        self.assertFalse(verify_merkle_proof("x", proof, root))

    def test_mining_and_verification(self):
        add_record("Alice -> Bob: 30", self.test_file)
        block = mine_block("Miner1", self.test_file)
        self.assertTrue(block["hash"].startswith("00"))
        self.assertEqual(block["records"][0], "reward -> Miner1: 50")

        is_valid, msg = verify_chain(self.test_file)
        self.assertTrue(is_valid, msg)

        data = load_chain(self.test_file)
        data["chain"][1]["records"][1] = "Alice -> Bob: 9999"
        save_chain(data, self.test_file)

        is_valid, msg = verify_chain(self.test_file)
        self.assertFalse(is_valid)
        self.assertIn("Block 1", msg)


if __name__ == "__main__":
    unittest.main()
