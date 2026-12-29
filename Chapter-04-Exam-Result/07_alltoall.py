"""Every department sends a message to every department."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank, size = comm.Get_rank(), comm.Get_size()

outgoing = [f"D{rank}->D{i}" for i in range(size)]
incoming = comm.alltoall(outgoing)
print(f"Department {rank} received {incoming}")
