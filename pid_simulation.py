"""
PID CONTROL SIMULATION
Author: Nil Süneyra Kılınç
Description:
This script simulates a PID-controlled temperature system using artificial 
temperature data generated from a sine function. It calculates PID output,
estimates energy consumption, and visualizes all results.
"""

from simple_pid import PID
import math
import matplotlib.pyplot as plt

# -------------------------------------------------------
# 1. PID Controller Setup
# -------------------------------------------------------
Kp = 5
Ki = 0.3
Kd = 0.1
pid = PID(Kp, Ki, Kd, setpoint=60)  # Target temperature: 60°C

# -------------------------------------------------------
# 2. Simulation Settings
# -------------------------------------------------------
energy = 0         # total accumulated energy
dt = 1             # time step (1 second)
steps = 100        # number of simulation cycles

voltage = 12       # constant voltage (V)
current = 0.8      # constant current (A)

# lists for plotting
temps = []
pid_outputs = []
energies = []

# -------------------------------------------------------
# 3. Simulation Loop
# -------------------------------------------------------
for step in range(steps):
    
    # Artificial temperature signal using sine wave
    temp = 50 + 15 * math.sin(step * 0.2)
    temps.append(temp)

    # PID output for this temperature
    control_output = pid(temp)
    pid_outputs.append(control_output)

    # Power consumption scaled by PID output (0–100%)
    power = voltage * current * (control_output / 100)

    # Accumulate energy
    energy += power * dt
    energies.append(energy)

    # Console output (optional)
    print(f"Step={step}  Temp={temp:.2f}  PID={control_output:.2f}  Energy={energy:.2f}")

# -------------------------------------------------------
# 4. Visualization
# -------------------------------------------------------
plt.figure(figsize=(10,5))

# Temperature graph
plt.subplot(2,1,1)
plt.plot(temps, label="Temperature", color="blue")
plt.plot([60]*steps, 'r--', label="Setpoint")
plt.title("PID Temperature Control")
plt.xlabel("Step")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.grid(True)

# PID output and Energy graph
plt.subplot(2,1,2)
plt.plot(pid_outputs, label="PID Output", color="green")
plt.plot(energies, label="Energy (J)", color="orange")
plt.title("PID Output & Energy Accumulation")
plt.xlabel("Step")
plt.ylabel("Value")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
