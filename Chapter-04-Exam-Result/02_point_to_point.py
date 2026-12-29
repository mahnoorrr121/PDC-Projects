"""Teacher (rank 0) sends one student's marks to the exam office (rank 1)."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

if rank == 0:
    comm.send({"name": "Ayesha", "marks": 86}, dest=1)
    print("Teacher sent the result")
elif rank == 1:
    print("Exam office received:", comm.recv(source=0))
