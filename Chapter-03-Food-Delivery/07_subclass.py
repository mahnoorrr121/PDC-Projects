"""Custom Process subclass for delivery riders."""
import multiprocessing

class Rider(multiprocessing.Process):
    def __init__(self, rider, area):
        super().__init__()
        self.rider = rider
        self.area = area

    def run(self):
        print(f"{self.rider} is delivering to {self.area}")

if __name__ == "__main__":
    for rider, area in [("Ahmed", "Clifton"), ("Bilal", "Gulshan"), ("Sara", "Saddar")]:
        p = Rider(rider, area)
        p.start()
        p.join()
