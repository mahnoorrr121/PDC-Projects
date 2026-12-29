"""Same idea, with the worker function imported from another module."""
import multiprocessing
from order_tasks import prepare_order

if __name__ == "__main__":
    for order_id in range(1, 4):
        p = multiprocessing.Process(target=prepare_order, args=(order_id,))
        p.start()
        p.join()
