from collections import deque
import threading
import time

NUM_PACKETS = 100
NUM_THREADS = 100


def process_packet(packet):
    # CPU-bound work: perform many integer operations to burn CPU cycles
    total = 0
    limit = 20000 + (packet % 100)
    for i in range(limit):
        total += i * i
    # keep a minimal print to avoid dominating run time with I/O
    print(f"[{threading.current_thread().name}] Processed packet {packet}")


def worker(q, lock):
    while True:
        with lock:
            if not q:
                return
            packet = q.popleft()
        process_packet(packet)


def main():
    q = deque(range(NUM_PACKETS))
    lock = threading.Lock()
    threads = []
    start = time.perf_counter()
    for i in range(NUM_THREADS):
        t = threading.Thread(target=worker, args=(q, lock), name=f"Worker-{i}")
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
    elapsed = time.perf_counter() - start
    print(f"Multithreaded ({NUM_THREADS} threads) elapsed: {elapsed:.4f}s")


if __name__ == "__main__":
    main()
