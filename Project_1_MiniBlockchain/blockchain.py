import hashlib
import json
import time

class Block:
    def __init__(self, index, transactions, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_data = str(self.index) + \
                     str(self.timestamp) + \
                     str(self.transactions) + \
                     str(self.previous_hash) + \
                     str(self.nonce)
        
        return hashlib.sha256(block_data.encode()).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty
        
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()
        
        print(f"Block {self.index} mined! Nonce: {self.nonce} | Hash: {self.hash}")

class Blockchain:
    def __init__(self):
        self.difficulty = 4
        self.chain = []
        self.chain.append(self.create_genesis_block())
    
    def create_genesis_block(self):
        genesis = Block(0, "Genesis Block", "0")
        genesis.mine_block(self.difficulty)
        return genesis
    
    def get_latest_block(self):
        return self.chain[-1]
    
    def add_block(self, transactions):
        new_block = Block(
            index=len(self.chain),
            transactions=transactions,
            previous_hash=self.get_latest_block().hash
        )
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)

    def validate_chain(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            if current_block.hash != current_block.calculate_hash():
                print(f"Block {i} has been tampered with!")
                return False
            
            if current_block.previous_hash != previous_block.hash:
                print(f"Block {i} is not linked to Block {i - 1}!")
                return False
        
        print("Blockchain is valid!")
        return True

# ============================================================
# Running the Blockchain
# ============================================================

my_chain = Blockchain()

my_chain.add_block("Ali sent 50 PKR to Sara")
my_chain.add_block("Sara sent 20 PKR to Ahmed")
my_chain.add_block("Ahmed sent 10 PKR to Ali")

print("\n--- Validating Chain ---")
my_chain.validate_chain()

print("\n--- Tampering with Block 1 ---")
my_chain.chain[1].transactions = "Ali sent 9999 PKR to Hacker"

print("\n--- Validating Chain After Tampering ---")
my_chain.validate_chain()