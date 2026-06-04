import control as ctrl
import matplotlib.pyplot as plt

G = ctrl.TransferFunction([5], [1,4,5])

kp = 10
ki = 6
kd = 2

C = ctrl.TransferFunction([kd,kp,ki],[1,0])

T = ctrl.feedback(C*G,1)

t,y = ctrl.step_response(T)

info = ctrl.step_info(T)

print("\n=== STEP RESPONSE INFO ===")
for key,value in info.items():
    print(f"{key}: {value}")

plt.figure(figsize=(8,5))

plt.plot(t,y,label="PID Terbaik")

plt.title("Respon Sistem dengan PID")
plt.xlabel("Waktu (s)")
plt.ylabel("Output")
plt.grid(True)
plt.legend()

plt.savefig("C:/Cruise Control PID_Yasmin/hasil grafik/tuned_pid.png")

plt.show()