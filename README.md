# PacketTest — Threading Experiments (CPU vs I/O)

Purpose
-------
Compare Python threading behavior for CPU-bound vs I/O-bound workloads and measure wall-clock timings across different thread counts.

High-level findings
-------------------
- Threads improve wall-clock time for I/O-bound workloads.
- Threads do not provide real parallel speedup for CPU-bound workloads in CPython due to the GIL; they can add overhead.

Representative results (NUM_PACKETS=100, averaged over 3 runs)
-----------------------------------------------------------------
- CPU mode:
  - Sequential avg: 0.0940s (0.0939, 0.0937, 0.0944)
  - Threads=4 avg: 0.1022s
  - Threads=8 avg: 0.1039s
  - Threads=100 avg: 0.1222s
- IO mode (IO_SLEEP=0.01):
  - Sequential avg: 1.0422s
  - Threads=4 avg: 0.2623s
  - Threads=8 avg: 0.1355s
  - Threads=100 avg: 0.0241s

Files
-----
- `compare_threads.py` — runs CPU/I-O experiments, averages results, reports timings. See [compare_threads.py](compare_threads.py)
- `sequential.py` — sequential runner for packet processing. See [sequential.py](sequential.py)
- `multithread.py` — threading-based worker-pool implementation using `threading.Lock`. See [multithread.py](multithread.py)
- `run_compare.py` — simple launcher for the tests. See [run_compare.py](run_compare.py)

How to run
----------
From the repository root run:

```bash
python3 threading-investigation/compare_threads.py
```

To run individual scripts:

```bash
python3  threading-investigation/sequential.py
python3  threading-investigation/multithread.py
```

Configuration
-------------
- Edit `NUM_PACKETS`, `THREAD_COUNTS`, `RUNS`, and `IO_SLEEP` at the top of `compare_threads.py` to change workload, thread counts, and averaging.
