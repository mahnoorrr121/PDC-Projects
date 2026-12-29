"""Two departments swap files.
Deadlock happens if BOTH call recv() first: each waits forever.
sendrecv() sends and receives together, so it is safe."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

if rank in (0, 1):
    other = 1 - rank
    mine = "CS results" if rank == 0 else "SE results"
    received = comm.sendrecv(mine, dest=other, source=other)
    print(f"Department {rank} sent '{mine}', received '{received}'")
