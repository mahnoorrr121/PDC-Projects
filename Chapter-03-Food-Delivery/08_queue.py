"""Producer (app) and consumer (kitchen) share a Queue."""
import multiprocessing
import time

MENU = ["Biryani", "Burger", "Pizza", "Karahi", "Roll"]

def app(queue):
    for dish in MENU:
        queue.put(dish)
        print(f"App: {dish} ordered", flush=True)
        time.sleep(0.5)
    queue.put(None)  # signals that no more orders are coming

def kitchen(queue):
    while (dish := queue.get()) is not None:
        print(f"Kitchen: cooking {dish}", flush=True)
        time.sleep(1)

if __name__ == "__main__":
    queue = multiprocessing.Queue()
    workers = [multiprocessing.Process(target=f, args=(queue,)) for f in (app, kitchen)]
    for p in workers:
        p.start()
    for p in workers:
        p.join()
