import hashlib
import json
import time

def store_evidence(data):
    block = {
        "timestamp": time.time(),
        "data": data
    }

    block_string = json.dumps(block, sort_keys=True).encode()
    block_hash = hashlib.sha256(block_string).hexdigest()

    return block_hash