"""Customer cancels an order, so its process is terminated."""
import multiprocessing
import time

def cook():
    for step in range(1, 11):
        print(f"Cooking step {step}", flush=True)
        time.sleep(1)

if __name__ == "__main__":
    p = multiprocessing.Process(target=cook)
    p.start()
    time.sleep(3)
    print("Customer cancelled the order!")
    p.terminate()
    p.join()
    print("Alive:", p.is_alive(), "| Exit code:", p.exitcode)
