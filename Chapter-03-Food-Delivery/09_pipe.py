"""Order prices pass through Pipes; the billing process adds 15% tax."""
import multiprocessing

def send_prices(conn):
    for price in (450, 700, 1200, 300):
        conn.send(price)
    conn.send(None)
    conn.close()

def add_tax(incoming, outgoing):
    while (price := incoming.recv()) is not None:
        outgoing.send((price, round(price * 1.15)))
    outgoing.send(None)

if __name__ == "__main__":
    price_out, price_in = multiprocessing.Pipe()
    bill_out, bill_in = multiprocessing.Pipe()
    sender = multiprocessing.Process(target=send_prices, args=(price_out,))
    billing = multiprocessing.Process(target=add_tax, args=(price_in, bill_out))
    sender.start()
    billing.start()
    while (bill := bill_in.recv()) is not None:
        print(f"Price Rs {bill[0]} -> with tax Rs {bill[1]}")
    sender.join()
    billing.join()
