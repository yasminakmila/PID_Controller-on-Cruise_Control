import control as ctrl
import matplotlib.pyplot as plt

G = ctrl.TransferFunction([5], [1,4,5])

kp_values = [1,5,10]

plt.figure(figsize=(8,5))

for kp in kp_values:

    C = ctrl.TransferFunction([kp],[1])

    T = ctrl.feedback(C*G,1)

    t,y = ctrl.step_response(T)

    plt.plot(t,y,label=f"Kp={kp}")

plt.title("Pengaruh Kp")
plt.xlabel("Waktu (s)")
plt.ylabel("Output")
plt.grid(True)
plt.legend()

plt.savefig("C:/Cruise Control PID_Yasmin/hasil grafik/pengaruh_kp.png")

plt.show()