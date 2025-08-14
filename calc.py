import numpy as np
import scipy.special as sp
import matplotlib.pyplot as plt
from scipy.special import jv

# Plot the relative power for each band
x = np.pi * np.linspace(0,1.5, 100) #radians
for v in range(0, 6):
    plt.plot(x / np.pi, (sp.jv(v, x))**2, label=f"Order {v}")

# Convert modulation depth into power for amplifier
V_pi = 5 # EOSpace half-wave voltage (volts)
V_pp = 2*V_pi #For full modulation depth of 360 deg
V_rms = V_pp/(2*np.sqrt(2))
Z_Ohm = 50 #Impedance of device typically (Ohms)
P_mW = (V_rms)**2/Z_Ohm * 1000
P_dBm = 10*np.log10(P_mW/1) #Required power
#PRF_dBm =
#PAmp_dBm =
print("Peak to peak volts %f" %V_pp)
print("Power input required in mW %f" %P_mW)
print("Power input required in dBm %f" %P_dBm)

plt.xlabel('Modulation depth (rad)')
plt.ylabel('Proportional Power %')
plt.grid(True)
plt.legend(title="Sideband Order")
plt.show()
