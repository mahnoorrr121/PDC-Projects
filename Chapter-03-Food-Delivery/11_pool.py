"""A pool of 4 workers calculates many bills in parallel."""
import multiprocessing

def total_bill(amount):
    return amount + 150  # delivery fee in Rs

if __name__ == "__main__":
    orders = [450, 700, 1200, 300, 950, 620, 1500, 800]
    with multiprocessing.Pool(processes=4) as pool:
        print("Final bills:", pool.map(total_bill, orders))
