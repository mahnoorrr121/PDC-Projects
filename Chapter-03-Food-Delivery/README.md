# Food Delivery System using Process-Based Parallelism

## Theory
Process-based parallelism runs tasks in separate processes, each with its own memory and Python interpreter. It avoids the GIL limit, so CPU work can use multiple cores. Processes exchange data with **Queues** and **Pipes**, and coordinate with tools such as **Barriers**.

## Use case
A food delivery app handles orders, cooking, billing, notifications and riders at the same time.

| File | Concept | Scenario |
|---|---|---|
| `01_spawning.py` | Spawn a process | New order |
| `02_spawning_namespace.py` | Import target from a module | Prepare order (`order_tasks.py`) |
| `03_naming.py` | Process names | Kitchen staff |
| `04_background.py` | Daemon process | Rider tracking |
| `05_no_daemon.py` | Non-daemon process | Notifications |
| `06_killing.py` | Terminate a process | Order cancellation |
| `07_subclass.py` | Subclass `Process` | Delivery riders |
| `08_queue.py` | Queue | App and kitchen |
| `09_pipe.py` | Pipe | Tax on bills |
| `10_barrier.py` | Barrier | Food and drinks ready |
| `11_pool.py` | Process pool | Bulk billing |

## How to run
Requires Python 3.8 or newer.

```bash
python 01_spawning.py
```

## Conclusion
Separate processes let independent tasks run together. Creating them has a cost, so very small tasks may run slower in parallel.

## Credit
Adapted from Chapter 3 of [Python Parallel Programming Cookbook, Second Edition](https://github.com/PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition) (Packt, MIT License).
## Author
Mahnoor Asif
