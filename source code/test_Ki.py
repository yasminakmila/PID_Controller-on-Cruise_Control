import control as ctrl
import matplotlib.pyplot as plt

G = ctrl.TransferFunction([5], [1,4,5])

kp = 5
ki_values = [0,2,5]

plt.figure(figsize=(8,5))

for ki in ki_values:

    C = ctrl.TransferFunction([kp,ki],[1,0])

    T = ctrl.feedback(C*G,1)

    t,y = ctrl.step_response(T)

    plt.plot(t,y,label=f"Ki={ki}")

plt.title("Pengaruh Ki")
plt.xlabel("Waktu (s)")
plt.ylabel("Output")
plt.grid(True)
plt.legend()

plt.savefig("C:/Cruise Control PID_Yasmin/hasil grafik/pengaruh_ki.png")

plt.show()