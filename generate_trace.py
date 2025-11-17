"""Generate a random trace file under the project traces/ directory.

This resolves the output path relative to the project root so the script
works regardless of the current working directory.
"""
from pathlib import Path
import random

# project root is the directory containing this file
project_root = Path(__file__).resolve().parent
out_path = project_root / 'traces' / 'trace4.txt'
out_path.parent.mkdir(parents=True, exist_ok=True)

random.seed(42)
# Generate 1000 accesses with varied patterns
with out_path.open('w') as f:
    for i in range(1000):
        op = random.choice(['R', 'R', 'R', 'W'])  # 75% reads, 25% writes
        addr = random.randint(0, 0x100000) & 0xFFFFF000  # Random addresses, block-aligned
        f.write(f"{op} 0x{addr:x}\n")
