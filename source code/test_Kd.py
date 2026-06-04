import control as ctrl
import matplotlib.pyplot as plt

G = ctrl.TransferFunction([5], [1,4,5])

kp = 5
ki = 2
kd_values = [0,1,3]

plt.figure(figsize=(8,5))

for kd in kd_values:

    C = ctrl.TransferFunction([kd,kp,ki],[1,0])

    T = ctrl.feedback(C*G,1)

    t,y = ctrl.step_response(T)

    plt.plot(t,y,label=f"Kd={kd}")

plt.title("Pengaruh Kd")
plt.xlabel("Waktu (s)")
plt.ylabel("Output")
plt.grid(True)
plt.legend()

plt.savefig("C:/Cruise Control PID_Yasmin/hasil grafik/pengaruh_kd.png")

plt.show()