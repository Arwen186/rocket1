import numpy as np
import matplotlib.pyplot as plt
import pyfiglet
import tkinter as tk

earth_gravity = 9.81
earth_radius = 6371000
dt = 0.01

class rocket:
        def __init__(self, name, mass, thrust, velocity, position, fuel, rocket_area, rocket_drag) -> None:
            self.name = name
            self.mass = mass
            self.thrust = thrust
            self.velocity = np.array(velocity, dtype= float)
            self.position = np.array(position, dtype=float)
            self.fuel = fuel
            self.rocket_area = rocket_area
            self.rocket_drag = rocket_drag

        def data(self):
             altitude = max(0, self.position[1])
             self.air_density = 1.225 * np.exp(-altitude / 8500)
             self.current_gravity = earth_gravity * (earth_radius / (earth_radius + altitude))**2
             self.weight = np.array([0, self.mass * self.current_gravity])
             self.speed = np.linalg.norm(self.velocity)

             if  self.speed > 1e-6:
                 self.drag_direction = -self.velocity / self.speed
             else:
                 self.drag_direction = np.array([0.0, 0.0])

             drag_magnitude = 0.5 * self.air_density * (self.speed**2) * self.rocket_drag * self.rocket_area
             self.drag_force_vector = drag_magnitude * self.drag_direction
             self.total_force = (self.thrust * np.array([0, 1])) + self.drag_force_vector - self.weight
             self.accel = self.total_force / self.mass
             self.velocity += self.accel * dt
             self.position  += self.velocity * dt

rco1 = rocket("user_rocket" ,549000, 7607000, [0, 0], [0, 0], 395000, 10.8, 0.42)

time = 0
times = []
heights = []
velocities = []
gravitys = []
drags = []

while time < 1000:
    rco1.data()
    altitude = rco1.position[1]
    time += dt
    times.append(time)
    heights.append(rco1.position[1] / 1000)
    velocities.append(rco1.speed / 1000)
    gravitys.append(rco1.current_gravity)
    drags.append(np.linalg.norm(rco1.drag_force_vector))
    
    if int(time * 10) % 10 == 0:
          print(f"time: {time:.1f}s altitude: {rco1.position[1]/1000:.2f}km velocity: {rco1.speed/1000:.3f}km/s gravity: {rco1.current_gravity:.3f} m/s2")

if plt is not None:
        plt.figure(figsize=(8, 10))
        plt.subplot(2, 2, 1)
        plt.plot(times, heights, color= "blue")
        plt.title("Rocket altitude over time")
        plt.xlabel("time (s)")
        plt.ylabel("altitude(km)")
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.subplot(2, 2, 2)
        plt.plot(times, gravitys, color= "red")
        plt.title("gravity decay with altitude")
        plt.xlabel("time (s)")
        plt.ylabel("gravity (m/s2)")
        plt.grid(True, linestyle='--', alpha=0.6)

        plt.subplot(2, 1, 2)
        plt.plot(times, drags, color= "green")
        plt.title("Air Resistance (drag)")
        plt.xlabel("time (s)")
        plt.ylabel("force (N)")
        plt.grid(True, linestyle='--', alpha=0.6)

        plt.tight_layout()
        plt.show()