import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path
from cache_simulator import Cache, simulate_trace, calculate_metrics, load_config

def vary_cache_sizes(trace_file, base_config):
    """Vary L1 cache sizes and measure performance"""
    results = []
    
    # Test different L1 cache sizes (keeping other params constant)
    l1_sizes = [8192, 16384, 32768, 65536, 131072]  # 8KB to 128KB
    
    for size in l1_sizes:
        config = base_config.copy()
        config['L1']['size'] = size
        config['L2']['size'] = 262144  # Keep L2 constant
        
        L1 = Cache(**config['L1'])
        L2 = Cache(**config['L2'])
        
        simulate_trace(trace_file, L1, L2)
        metrics = calculate_metrics(L1, L2)
        
        results.append({
            'L1_Size_KB': size / 1024,
            'L1_Hit_Rate': metrics['L1_hit_rate'] * 100,
            'L1_Miss_Rate': metrics['L1_miss_rate'] * 100,
            'AMAT': metrics['AMAT']
        })
    
    return pd.DataFrame(results)

def compare_write_policies(trace_file, base_config):
    """Compare write-through vs write-back"""
    results = []
    
    for write_policy in ['write-through', 'write-back']:
        config = base_config.copy()
        config['L1']['write_policy'] = write_policy
        config['L2']['write_policy'] = write_policy
        
        L1 = Cache(**config['L1'])
        L2 = Cache(**config['L2'])
        
        simulate_trace(trace_file, L1, L2)
        metrics = calculate_metrics(L1, L2)
        
        results.append({
            'Write_Policy': write_policy,
            'L1_Hit_Rate': metrics['L1_hit_rate'] * 100,
            'AMAT': metrics['AMAT']
        })
    
    return pd.DataFrame(results)

if __name__ == "__main__":
    config = load_config()

    # Resolve paths relative to the project root so this script works
    # regardless of the current working directory.
    project_root = Path(__file__).resolve().parents[1]
    trace_file = project_root / 'traces' / 'trace4.txt'  # Use trace with writes

    # Create plots directory if needed
    plots_dir = project_root / 'plots'
    plots_dir.mkdir(parents=True, exist_ok=True)
    
    # Plot 1: Cache size vs Hit Rate
    print("Generating cache size analysis...")
    df_sizes = vary_cache_sizes(trace_file, config)
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df_sizes, x='L1_Size_KB', y='L1_Hit_Rate', marker='o')
    plt.title('L1 Cache Size vs Hit Rate', fontsize=14, fontweight='bold')
    plt.xlabel('L1 Cache Size (KB)')
    plt.ylabel('Hit Rate (%)')
    plt.grid(True, alpha=0.3)
    plt.savefig(plots_dir / 'cache_size_vs_hitrate.png', dpi=300, bbox_inches='tight')
    print(f"Saved: {plots_dir / 'cache_size_vs_hitrate.png'}")
    
    # Plot 2: Cache size vs AMAT
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df_sizes, x='L1_Size_KB', y='AMAT', marker='o', color='red')
    plt.title('L1 Cache Size vs AMAT', fontsize=14, fontweight='bold')
    plt.xlabel('L1 Cache Size (KB)')
    plt.ylabel('AMAT (cycles)')
    plt.grid(True, alpha=0.3)
    plt.savefig(plots_dir / 'cache_size_vs_amat.png', dpi=300, bbox_inches='tight')
    print(f"Saved: {plots_dir / 'cache_size_vs_amat.png'}")
    
    # Plot 3: Write policy comparison
    print("Generating write policy comparison...")
    df_policies = compare_write_policies(trace_file, config)
    
    plt.figure(figsize=(8, 6))
    sns.barplot(data=df_policies, x='Write_Policy', y='AMAT')
    plt.title('Write Policy Comparison: AMAT', fontsize=14, fontweight='bold')
    plt.xlabel('Write Policy')
    plt.ylabel('AMAT (cycles)')
    plt.savefig(plots_dir / 'write_policy_comparison.png', dpi=300, bbox_inches='tight')
    print(f"Saved: {plots_dir / 'write_policy_comparison.png'}")
    
    print("\nAll plots generated successfully!")