"""Exam hall desks arranged as a grid: find each desk's neighbours."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rows, cols = MPI.Compute_dims(comm.Get_size(), 2)
hall = comm.Create_cart((rows, cols), periods=(True, True))

row, col = hall.Get_coords(hall.Get_rank())
up, down = hall.Shift(0, 1)
left, right = hall.Shift(1, 1)
print(f"Desk {hall.Get_rank()} (row {row}, col {col}): "
      f"up={up} down={down} left={left} right={right}")
