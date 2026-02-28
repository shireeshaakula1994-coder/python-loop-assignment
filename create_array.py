import numpy as np
temps_celsius=np.array([22,25,28,24,26])
F=temps_celsius*1.8+32
print("Celsius:",temps_celsius)
print("Fahrenheit:",F)
print("Average Fahrenheit:",np.round(np.mean(F),1))