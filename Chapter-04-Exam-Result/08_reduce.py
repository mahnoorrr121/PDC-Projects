"""Counts of passed students from all sections are added together."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

passed = 20 + rank * 3
total = comm.reduce(passed, op=MPI.SUM, root=0)
print(f"Section {rank}: {passed} passed")
if rank == 0:
    print("Total passed students:", total)
