"""Clinic appointment web app, served from a Docker container."""
from flask import Flask

app = Flask(__name__)

APPOINTMENTS = [
    ("Ali Khan", "Dr. Sana", "10:00 AM"),
    ("Hira Shah", "Dr. Imran", "11:30 AM"),
    ("Usman Raza", "Dr. Sana", "01:00 PM"),
]


@app.route("/")
def home():
    rows = "".join(
        f"<tr><td>{patient}</td><td>{doctor}</td><td>{time}</td></tr>"
        for patient, doctor, time in APPOINTMENTS
    )
    return (
        "<h1>City Clinic Appointments</h1>"
        "<table border='1' cellpadding='8'>"
        "<tr><th>Patient</th><th>Doctor</th><th>Time</th></tr>"
        f"{rows}</table>"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
