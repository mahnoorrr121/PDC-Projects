"""Each exam checker process reports in."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
print(f"Examiner {comm.Get_rank()} of {comm.Get_size()} is ready")
