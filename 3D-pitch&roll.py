import serial
import time
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

ser = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.set_xlim([-1, 1])
ax.set_ylim([-1, 1])
ax.set_zlim([-1, 1])
ax.set_xlabel('X (Roll)')
ax.set_ylabel('Y (Pitch)')
ax.set_zlabel('Z (Up)')
ax.set_title('3D Pitch & Roll Visualization')

while True:
    try:
        data = ser.readline().decode().strip()
        if data:
            parts = data.split(',')
            if len(parts) >= 2:
                pitch = float(parts[0])
                roll = float(parts[1])

                # Convert to radians
                pitch_rad = np.radians(pitch)
                roll_rad = np.radians(roll)

                # Compute direction
                x = np.sin(roll_rad)
                y = np.sin(pitch_rad)
                z = np.cos(pitch_rad) * np.cos(roll_rad)

                ax.cla()
                ax.quiver(0, 0, 0, x, y, z, color='blue', length=1)
                ax.set_xlim([-1, 1])
                ax.set_ylim([-1, 1])
                ax.set_zlim([-1, 1])
                ax.set_xlabel('X (Roll)')
                ax.set_ylabel('Y (Pitch)')
                ax.set_zlabel('Z (Up)')
                plt.draw()
                plt.pause(0.05)
    except KeyboardInterrupt:
        break

ser.close()
