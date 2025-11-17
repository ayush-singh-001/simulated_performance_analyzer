# Cache Hierarchy Simulator - Assignment 4

## Project Structure

```
simulated_performance_analyzer/
├── sim/                          # Simulator scripts
│   ├── cache_simulator.py        # Core 2-level cache simulator
│   ├── benchmark.py              # Benchmark testing across traces
│   ├── plot_analysis.py          # Cache policy visualization
│   └── io_simulation.py          # I/O strategy comparison
├── traces/                       # Memory access trace files
│   ├── trace1.txt                # Mixed read/write pattern
│   ├── trace2.txt                # Sequential access pattern
│   ├── trace3.txt                # Small working set with writes
│   └── trace4.txt                # Large random access pattern
├── plots/                        # Generated visualizations
│   ├── cache_size_vs_hitrate.png
│   ├── cache_size_vs_amat.png
│   ├── write_policy_comparison.png
│   └── io_strategy_comparison.png
├── config.json                   # Cache configuration parameters
├── io_strategy_analysis.pdf      # Written reflection document
└── README.md                     # This file
```

## Requirements

- Python 3.x
- pandas
- seaborn
- matplotlib

## Installation

```
python -m venv venv
.\venv\Scripts\activate  # On Windows
pip install pandas seaborn matplotlib
```

## Usage

### Run Basic Cache Simulator
```
python sim/cache_simulator.py
```

### Run Benchmark on All Traces
```
python sim/benchmark.py
```

### Generate Analysis Plots
```
python sim/plot_analysis.py
```

### Run I/O Strategy Comparison
```
python sim/io_simulation.py
```

## Features

- **2-Level Cache Simulator** (L1 + L2)
  - Configurable cache size, block size, and associativity
  - LRU replacement policy
  - Write-through and write-back support
  
- **Performance Metrics**
  - Hit/miss rates for both cache levels
  - AMAT (Average Memory Access Time) calculation
  
- **Visualization**
  - Cache size vs hit rate analysis
  - Cache size vs AMAT trade-offs
  - Write policy comparison
  - I/O strategy comparison (Programmed I/O vs DMA)

## Configuration

Edit `config.json` to modify cache parameters:
- `size`: Cache size in bytes
- `block_size`: Block/line size in bytes
- `associativity`: Set associativity
- `replacement_policy`: Currently supports "LRU"
- `write_policy`: "write-through" or "write-back"

## Assignment Deliverables

All required deliverables are complete:
1. ✅ Cache simulator with 2-level hierarchy
2. ✅ Benchmark testing with multiple traces
3. ✅ Policy analysis with visualizations
4. ✅ I/O strategy simulation
5. ✅ Written reflection on optimization scenarios
