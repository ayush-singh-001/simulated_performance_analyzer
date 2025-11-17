import sys
from pathlib import Path

sys.path.append('.')
from cache_simulator import Cache, load_config, simulate_trace, calculate_metrics

def run_benchmark(trace_files, config):
    results = []
    
    for trace_file in trace_files:
        print(f"\n{'='*60}")
        print(f"Running benchmark on: {trace_file}")
        print(f"{'='*60}")
        
        # Create fresh cache instances for each trace
        L1 = Cache(**config['L1'])
        L2 = Cache(**config['L2'])
        
        # Simulate the trace
        simulate_trace(trace_file, L1, L2)
        
        # Calculate metrics
        metrics = calculate_metrics(L1, L2)
        metrics['trace_file'] = trace_file
        results.append(metrics)
        
        # Print results
        print(f"L1 Hits: {metrics['L1_hits']}, Misses: {metrics['L1_misses']}")
        print(f"L1 Hit Rate: {metrics['L1_hit_rate']:.2%}")
        print(f"L2 Hits: {metrics['L2_hits']}, Misses: {metrics['L2_misses']}")
        print(f"L2 Hit Rate: {metrics['L2_hit_rate']:.2%}")
        print(f"AMAT: {metrics['AMAT']:.2f} cycles")
    
    return results

if __name__ == "__main__":
    config = load_config()
    
    # Resolve traces relative to the project root to avoid CWD issues
    project_root = Path(__file__).resolve().parents[1]
    trace_files = [
        project_root / 'traces' / 'trace1.txt',
        project_root / 'traces' / 'trace2.txt',
        project_root / 'traces' / 'trace3.txt'
    ]
    
    results = run_benchmark(trace_files, config)
    
    print(f"\n{'='*60}")
    print("BENCHMARK SUMMARY")
    print(f"{'='*60}")
    for result in results:
        print(f"{result['trace_file']}: AMAT = {result['AMAT']:.2f} cycles, "
              f"L1 Hit Rate = {result['L1_hit_rate']:.2%}")
