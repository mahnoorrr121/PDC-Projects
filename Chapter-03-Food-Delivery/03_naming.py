"""Named processes show which staff member is working."""
import multiprocessing
import time

def work():
    name = multiprocessing.current_process().name
    print(f"{name} started")
    time.sleep(2)
    print(f"{name} finished")

if __name__ == "__main__":
    chef = multiprocessing.Process(name="Chef Ali", target=work)
    default = multiprocessing.Process(target=work)
    chef.start()
    default.start()
    chef.join()
    default.join()
