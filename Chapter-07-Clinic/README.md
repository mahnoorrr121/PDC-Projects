# Clinic Appointment System in a Docker Container

## Theory
Cloud computing delivers computing resources over the internet. **Containers** package an application with its dependencies, so it runs the same way on a laptop or a cloud server. **Docker** builds an *image* from a `Dockerfile` and runs it as a *container*.

## Use case
A clinic shows the day's appointments on a small Flask web page that can be deployed anywhere Docker runs.

## Files
| File | Purpose |
|---|---|
| `app.py` | Flask web app |
| `Dockerfile` | Steps to build the image |
| `requirements.txt` | Python packages |

## How to run
```bash
docker build -t clinic-app .
docker run --rm -p 5000:5000 clinic-app
```
Open http://localhost:5000 in a browser.

## Conclusion
Containers make deployment repeatable. This uses Flask's development server, which is meant for learning, not production.

## Credit
Adapted from Chapter 7 of [Python Parallel Programming Cookbook, Second Edition](https://github.com/PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition) (Packt, MIT License).
