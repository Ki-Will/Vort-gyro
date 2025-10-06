# this is for the first task 2D and pitch only


import serial
import matplotlib.pyplot as plt
import time

import utils.transport
import utils.session
# always remember to change the port when you want to make sure that it 
# runs well and timeout can be changed in case there are problems that might
# delay the connection or serial print
ser = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)

plt.ion()
fig, ax = plt.subplots()
xdata, ydata = [], []
line, = ax.plot([], [], 'r-')
ax.set_xlim(0, 100)
ax.set_ylim(-90, 90)
ax.set_xlabel('Time Step')
ax.set_ylabel('Pitch (°)')

while True:
    try:
        data = ser.readline().decode().strip()
        if data:
            pitch = float(data.split(',')[0])
            ydata.append(pitch)
            xdata.append(len(ydata))
            if len(xdata) > 100:
                xdata = xdata[-100:]
                ydata = ydata[-100:]
            line.set_xdata(xdata)
            line.set_ydata(ydata)
            plt.pause(0.01)
            plt.draw()
    except KeyboardInterrupt:
        break

ser.close()
