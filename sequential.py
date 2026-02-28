from collections import deque
import threading
import time

NUM_PACKETS = 100


def process_packet(packet):
    # CPU-bound work: perform many integer operations to burn CPU cycles
    total = 0
    limit = 20000 + (packet % 100)
    for i in range(limit):
        total += i * i
    print(f"[{threading.current_thread().name}] Processed packet {packet}")


def main():
    q = deque(range(NUM_PACKETS))
    start = time.perf_counter()
    while q:
        packet = q.popleft()
        process_packet(packet)
    elapsed = time.perf_counter() - start
    print(f"Sequential elapsed: {elapsed:.4f}s")


if __name__ == "__main__":
    main()
