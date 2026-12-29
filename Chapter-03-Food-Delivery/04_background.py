"""Daemon process (GPS tracking) stops when the main program ends."""
import multiprocessing
import time

def track_rider():
    while True:
        print("Tracking rider location...", flush=True)
        time.sleep(0.5)

def save_receipt():
    time.sleep(2)
    print("Receipt saved", flush=True)

if __name__ == "__main__":
    tracker = multiprocessing.Process(target=track_rider, daemon=True)
    receipt = multiprocessing.Process(target=save_receipt, daemon=False)
    tracker.start()
    receipt.start()
    receipt.join()
    print("Main program ends, tracker stops too")
