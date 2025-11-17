import json
import math
from pathlib import Path

class CacheLine:
    def __init__(self, tag=None, valid=False, dirty=False):
        self.tag = tag
        self.valid = valid
        self.dirty = dirty
        self.last_used = 0  # For LRU tracking

class CacheSet:
    def __init__(self, associativity):
        self.lines = [CacheLine() for _ in range(associativity)]

    def find_line(self, tag):
        for line in self.lines:
            if line.valid and line.tag == tag:
                return line
        return None

    def evict_line(self):
        # Returns the line with the oldest last_used value (LRU policy)
        return min(self.lines, key=lambda line: line.last_used)

    def add_line(self, tag, current_time):
        line = self.evict_line()
        line.tag = tag
        line.valid = True
        line.dirty = False
        line.last_used = current_time
        return line

class Cache:
    def __init__(self, size, block_size, associativity, replacement_policy, write_policy):
        self.size = size
        self.block_size = block_size
        self.associativity = associativity
        self.replacement_policy = replacement_policy
        self.write_policy = write_policy

        self.num_blocks = size // block_size
        self.num_sets = self.num_blocks // associativity

        # Initialize cache sets
        self.sets = [CacheSet(associativity) for _ in range(self.num_sets)]

        # Statistics tracking
        self.hits = 0
        self.misses = 0
        
        # Counter to keep track of time for LRU
        self.current_time = 0

    def access(self, address, is_write=False):
        self.current_time += 1
        
        # Calculate set index and tag
        block_addr = address // self.block_size
        set_index = block_addr % self.num_sets
        tag = block_addr // self.num_sets
        
        current_set = self.sets[set_index]
        
        # Search for tag in set lines
        line = current_set.find_line(tag)
        
        if line:
            # Cache hit
            self.hits += 1
            line.last_used = self.current_time

            if is_write:
                if self.write_policy == "write-back":
                    line.dirty = True
                    # Write-back: no extra penalty on hit
                    return True
                else:  # write-through
                    # Write-through: must write to lower level immediately
                    # This adds extra time (simulated by returning penalty)
                    return True
            
            return True  # hit

        else:
            # Cache miss
            self.misses += 1
            replaced_line = current_set.evict_line()
            
            # Check if evicted line needs write-back
            write_back_needed = replaced_line.valid and replaced_line.dirty and (self.write_policy == "write-back")
            
            # Insert new cache line
            replaced_line.tag = tag
            replaced_line.valid = True
            replaced_line.dirty = is_write and (self.write_policy == "write-back")
            replaced_line.last_used = self.current_time
            
            # Return whether write-back was needed (affects timing)
            return False


def calculate_metrics(L1, L2, l1_hit_time=1, l2_hit_time=10, memory_time=100, write_through_penalty=10):
    """
    Calculate hit/miss rates and AMAT for 2-level cache
    
    Write-through adds penalty on every write
    Write-back adds penalty only on dirty evictions
    """
    total_accesses_L1 = L1.hits + L1.misses
    total_accesses_L2 = L2.hits + L2.misses
    
    if total_accesses_L1 == 0:
        return None
    
    L1_hit_rate = L1.hits / total_accesses_L1
    L1_miss_rate = L1.misses / total_accesses_L1
    
    if total_accesses_L2 > 0:
        L2_hit_rate = L2.hits / total_accesses_L2
        L2_miss_rate = L2.misses / total_accesses_L2
    else:
        L2_hit_rate = 0
        L2_miss_rate = 0
    
    # Base AMAT calculation
    AMAT = l1_hit_time + L1_miss_rate * (l2_hit_time + L2_miss_rate * memory_time)
    
    # Add write policy overhead
    if L1.write_policy == "write-through":
        # Estimate: assume 25% of accesses are writes
        write_ratio = 0.25
        AMAT += write_ratio * write_through_penalty
    
    return {
        'L1_hits': L1.hits,
        'L1_misses': L1.misses,
        'L1_hit_rate': L1_hit_rate,
        'L1_miss_rate': L1_miss_rate,
        'L2_hits': L2.hits,
        'L2_misses': L2.misses,
        'L2_hit_rate': L2_hit_rate,
        'L2_miss_rate': L2_miss_rate,
        'AMAT': AMAT
    }

def simulate_trace(trace_file, L1, L2):
    # Accept either a Path or a string
    trace_path = Path(trace_file)
    with trace_path.open('r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            op, addr_str = line.split()
            address = int(addr_str, 16)
            is_write = (op == 'W')

            hit_L1 = L1.access(address, is_write)
            if not hit_L1:
                # Miss in L1 triggers access in L2
                hit_L2 = L2.access(address, is_write)
                # If miss in L2: memory access simulated (no effect here)

def load_config(filename="config.json"):
    with open(filename, 'r') as f:
        config = json.load(f)
    return config

if __name__ == "__main__":
    config = load_config()
    print("Cache Config Loaded:")
    print(config)

    # Initialize L1 and L2 caches
    L1 = Cache(**config['L1'])
    L2 = Cache(**config['L2'])

    # Resolve a sensible default trace path relative to the project root.
    # Use the repository layout: project_root/traces/trace1.txt
    project_root = Path(__file__).resolve().parents[1]
    trace_path = project_root / 'traces' / 'trace1.txt'

    if not trace_path.exists():
        raise FileNotFoundError(f"Trace file not found: {trace_path}\nPlease create the trace file or update the path.")

    simulate_trace(trace_path, L1, L2)

    print(f"L1 Cache Hits: {L1.hits}, Misses: {L1.misses}")
    print(f"L2 Cache Hits: {L2.hits}, Misses: {L2.misses}")

    # Simple test: Access a few fixed addresses
    addresses = [0x10, 0x20, 0x10, 0x2000, 0x10, 0x20, 0x3000]
    for addr in addresses:
        hit_L1 = L1.access(addr, is_write=False)
        if not hit_L1:
            # Miss in L1, try L2
            hit_L2 = L2.access(addr, is_write=False)
            # If miss in L2, memory access (not simulated in detail)
    
    metrics = calculate_metrics(L1, L2)
    print("\n=== Cache Performance Metrics ===")
    print(f"L1 Hits: {metrics['L1_hits']}, Misses: {metrics['L1_misses']}")
    print(f"L1 Hit Rate: {metrics['L1_hit_rate']:.2%}, Miss Rate: {metrics['L1_miss_rate']:.2%}")
    print(f"L2 Hits: {metrics['L2_hits']}, Misses: {metrics['L2_misses']}")
    print(f"L2 Hit Rate: {metrics['L2_hit_rate']:.2%}, Miss Rate: {metrics['L2_miss_rate']:.2%}")
    print(f"AMAT: {metrics['AMAT']:.2f} cycles")

