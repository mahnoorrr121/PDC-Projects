"""Non-daemon processes finish their work even after main code ends."""
import multiprocessing
import time

def notify(channel):
    time.sleep(1)
    print(f"{channel} notification sent")

if __name__ == "__main__":
    for channel in ("SMS", "Email"):
        multiprocessing.Process(target=notify, args=(channel,), daemon=False).start()
    print("Main code finished, waiting for notifications")
