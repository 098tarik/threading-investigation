import time
from collections import deque
import threading

# Configuration
NUM_PACKETS = 100
THREAD_COUNTS = [4, 8, 100]
RUNS = 3
# I/O sleep duration (seconds). Lower this to avoid long sequential I/O runs.
IO_SLEEP = 0.01


def process_packet_cpu(packet):
    # CPU-bound work: perform many integer operations to burn CPU cycles
    total = 0
    limit = 20000 + (packet % 100)
    for i in range(limit):
        total += i * i


def process_packet_io(packet):
    # I/O-bound work: simulate blocking I/O with sleep
    time.sleep(IO_SLEEP)


def run_sequential(mode):
    start = time.perf_counter()
    if mode == "cpu":
        for p in range(NUM_PACKETS):
            process_packet_cpu(p)
    else:
        for p in range(NUM_PACKETS):
            process_packet_io(p)
    return time.perf_counter() - start


def worker(q, lock, fn):
    while True:
        with lock:
            if not q:
                return
            packet = q.popleft()
        fn(packet)


def run_multithread(mode, num_threads):
    fn = process_packet_cpu if mode == "cpu" else process_packet_io
    q = deque(range(NUM_PACKETS))
    lock = threading.Lock()
    threads = []
    start = time.perf_counter()
    for i in range(num_threads):
        t = threading.Thread(target=worker, args=(q, lock, fn), name=f"Worker-{i}")
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
    return time.perf_counter() - start


def summarize(mode):
    print(f"\nMode: {mode.upper()} (NUM_PACKETS={NUM_PACKETS})")
    # baseline sequential
    seq_times = [run_sequential(mode) for _ in range(RUNS)]
    print(f"  Sequential avg: {sum(seq_times)/len(seq_times):.4f}s (runs: {', '.join(f'{t:.4f}' for t in seq_times)})")

    for tc in THREAD_COUNTS:
        mt_times = [run_multithread(mode, tc) for _ in range(RUNS)]
        avg = sum(mt_times) / len(mt_times)
        print(f"  Threads={tc:3d} avg: {avg:.4f}s (runs: {', '.join(f'{t:.4f}' for t in mt_times)})")


def main():
    print("Compare CPU-bound vs I/O-bound using threading (note: GIL affects CPU tests)")
    summarize("cpu")
    summarize("io")


if __name__ == "__main__":
    main()
