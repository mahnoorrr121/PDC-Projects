# University Exam Result System using MPI

## Theory
MPI (Message Passing Interface) runs several processes that do not share memory. Each process has a **rank** and they cooperate by sending messages. `mpi4py` lets Python use MPI.

## Use case
A university divides result processing among examiners and departments, then combines the results.

| File | Concept | Scenario |
|---|---|---|
| `01_hello.py` | Rank and size | Examiners report in |
| `02_point_to_point.py` | send / recv | Teacher sends marks |
| `03_deadlock_solved.py` | Avoiding deadlock | Departments swap results |
| `04_broadcast.py` | bcast | Passing marks |
| `05_scatter.py` | scatter | Divide answer sheets |
| `06_gather.py` | gather | Collect top scores |
| `07_alltoall.py` | alltoall | Department messages |
| `08_reduce.py` | reduce | Total passed students |
| `09_virtual_topology.py` | Cartesian topology | Exam hall seating |

## How to run
Requires Python, an MPI library (MS-MPI on Windows) and mpi4py.

```bash
pip install mpi4py
mpiexec -n 4 python 01_hello.py
```

## Conclusion
Collective operations such as scatter and reduce split work and combine results with little code. Output order can change between runs.

## Credit
Adapted from Chapter 4 of [Python Parallel Programming Cookbook, Second Edition](https://github.com/PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition) (Packt, MIT License).
