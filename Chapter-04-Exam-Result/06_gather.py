"""The head examiner collects the top score from each section."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

top = 70 + (rank * 7) % 30
scores = comm.gather(top, root=0)
if rank == 0:
    print("Top score of each section:", scores)
