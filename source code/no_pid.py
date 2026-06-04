import control as ctrl
import matplotlib.pyplot as plt

# Plant Cruise Control
G = ctrl.TransferFunction([5], [1, 4, 5])

t, y = ctrl.step_response(G)

plt.figure(figsize=(8,5))
plt.plot(t, y)
plt.grid(True)
plt.title("Plant Tanpa PID")
plt.xlabel("Waktu (s)")
plt.ylabel("Kecepatan")
plt.savefig("C:/Cruise Control PID_Yasmin/hasil grafik/no_pid.png")
plt.show()