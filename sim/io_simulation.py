import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def programmed_io_time(transfer_size, bytes_per_transfer=4, cycles_per_transfer=10, cpu_overhead=5):
    """
    Programmed I/O: CPU handles each transfer
    
    Args:
        transfer_size: Total bytes to transfer
        bytes_per_transfer: Bytes per I/O operation
        cycles_per_transfer: Cycles for each I/O operation
        cpu_overhead: Additional CPU overhead per transfer
    """
    num_transfers = transfer_size // bytes_per_transfer
    total_cycles = num_transfers * (cycles_per_transfer + cpu_overhead)
    return total_cycles

def dma_time(transfer_size, setup_cycles=100, bytes_per_cycle=4, interrupt_overhead=50):
    """
    DMA: Direct memory access with setup and interrupt overhead
    
    Args:
        transfer_size: Total bytes to transfer
        setup_cycles: Initial DMA setup time
        bytes_per_cycle: DMA transfer rate
        interrupt_overhead: Time to handle completion interrupt
    """
    transfer_cycles = transfer_size // bytes_per_cycle
    total_cycles = setup_cycles + transfer_cycles + interrupt_overhead
    return total_cycles

def compare_io_strategies():
    """Compare Programmed I/O vs DMA for various transfer sizes"""
    
    # Test different transfer sizes (in bytes)
    transfer_sizes = [64, 256, 1024, 4096, 16384, 65536, 262144, 1048576]
    
    results = []
    
    for size in transfer_sizes:
        pio_time = programmed_io_time(size)
        dma_time_result = dma_time(size)
        
        results.append({
            'Transfer_Size_KB': size / 1024,
            'Programmed_IO': pio_time,
            'DMA': dma_time_result,
            'Speedup': pio_time / dma_time_result if dma_time_result > 0 else 0
        })
    
    return pd.DataFrame(results)

if __name__ == "__main__":
    print("I/O Strategy Analysis: Programmed I/O vs DMA\n")
    print("="*60)
    
    df = compare_io_strategies()
    
    # Print results
    print("\nTransfer Time Comparison (in cycles):")
    print(df.to_string(index=False))
    
    # Resolve plots directory relative to the project root and create it
    project_root = Path(__file__).resolve().parents[1]
    plots_dir = project_root / 'plots'
    plots_dir.mkdir(parents=True, exist_ok=True)

    # Create visualization
    plt.figure(figsize=(12, 6))
    
    plt.subplot(1, 2, 1)
    plt.plot(df['Transfer_Size_KB'], df['Programmed_IO'], marker='o', label='Programmed I/O', linewidth=2)
    plt.plot(df['Transfer_Size_KB'], df['DMA'], marker='s', label='DMA', linewidth=2)
    plt.xlabel('Transfer Size (KB)', fontsize=12)
    plt.ylabel('Time (cycles)', fontsize=12)
    plt.title('I/O Strategy Comparison', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xscale('log')
    plt.yscale('log')
    
    plt.subplot(1, 2, 2)
    plt.plot(df['Transfer_Size_KB'], df['Speedup'], marker='o', color='green', linewidth=2)
    plt.xlabel('Transfer Size (KB)', fontsize=12)
    plt.ylabel('DMA Speedup (x)', fontsize=12)
    plt.title('DMA Speedup over Programmed I/O', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.xscale('log')
    plt.axhline(y=1, color='r', linestyle='--', alpha=0.5, label='Break-even')
    plt.legend()
    
    plt.tight_layout()
    out_png = plots_dir / 'io_strategy_comparison.png'
    plt.savefig(out_png, dpi=300, bbox_inches='tight')
    print(f"\nPlot saved: {out_png}")

    # Save data to CSV for report
    out_csv = plots_dir / 'io_comparison_data.csv'
    df.to_csv(out_csv, index=False)
    print(f"Data saved: {out_csv}")
