import serial
import time
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

ser = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.set_title('3D Orientation (Pitch, Roll, Yaw)')

while True:
    try:
        data = ser.readline().decode().strip()
        if data:
            parts = data.split(',')
            if len(parts) == 3:
                pitch, roll, yaw = map(float, parts)

                pitch = np.radians(pitch)
                roll = np.radians(roll)
                yaw = np.radians(yaw)

                # Rotation matrices
                Rx = np.array([[1, 0, 0],
                               [0, np.cos(roll), -np.sin(roll)],
                               [0, np.sin(roll), np.cos(roll)]])
                Ry = np.array([[np.cos(pitch), 0, np.sin(pitch)],
                               [0, 1, 0],
                               [-np.sin(pitch), 0, np.cos(pitch)]])
                Rz = np.array([[np.cos(yaw), -np.sin(yaw), 0],
                               [np.sin(yaw), np.cos(yaw), 0],
                               [0, 0, 1]])

                R = np.dot(Rz, np.dot(Ry, Rx))
                v = np.dot(R, np.array([0, 0, 1]))

                ax.cla()
                ax.quiver(0, 0, 0, v[0], v[1], v[2], color='red', length=1)
                ax.set_xlim([-1, 1])
                ax.set_ylim([-1, 1])
                ax.set_zlim([-1, 1])
                ax.set_xlabel('X (Roll)')
                ax.set_ylabel('Y (Pitch)')
                ax.set_zlabel('Z (Yaw)')
                plt.draw()
                plt.pause(0.05)
    except KeyboardInterrupt:
        break

ser.close()
