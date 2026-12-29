"""The passing marks are announced to every examiner."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

passing = 50 if rank == 0 else None
passing = comm.bcast(passing, root=0)
print(f"Examiner {rank}: passing marks = {passing}")
