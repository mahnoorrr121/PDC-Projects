"""One new process for each incoming order."""
import multiprocessing

def take_order(order_id):
    print(f"Order #{order_id} received by a new process")

if __name__ == "__main__":
    for order_id in range(1, 6):
        p = multiprocessing.Process(target=take_order, args=(order_id,))
        p.start()
        p.join()
