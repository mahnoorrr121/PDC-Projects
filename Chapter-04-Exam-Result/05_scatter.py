"""Answer sheets are divided among examiners."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank, size = comm.Get_rank(), comm.Get_size()

sheets = None
if rank == 0:
    rolls = list(range(101, 113))
    sheets = [rolls[i::size] for i in range(size)]

mine = comm.scatter(sheets, root=0)
print(f"Examiner {rank} checks roll numbers {mine}")
