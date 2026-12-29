"""Rider leaves only when both food and drinks are ready."""
import multiprocessing
import time

def station(name, seconds, barrier):
    time.sleep(seconds)
    print(f"{name} ready, waiting", flush=True)
    barrier.wait()
    print(f"{name} handed to rider", flush=True)

if __name__ == "__main__":
    barrier = multiprocessing.Barrier(2)
    jobs = [multiprocessing.Process(target=station, args=(n, s, barrier))
            for n, s in (("Food", 3), ("Drinks", 1))]
    for p in jobs:
        p.start()
    for p in jobs:
        p.join()
