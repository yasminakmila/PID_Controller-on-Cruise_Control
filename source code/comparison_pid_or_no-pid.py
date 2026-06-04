import control as ctrl
import matplotlib.pyplot as plt

G = ctrl.TransferFunction([5], [1, 4, 5])

t1, y1 = ctrl.step_response(G)
kp = 10
ki = 6
kd = 2

C = ctrl.TransferFunction(
    [kd, kp, ki],
    [1, 0]
)

T = ctrl.feedback(C * G, 1)
t2, y2 = ctrl.step_response(T)

info = ctrl.step_info(T)
print("\n===== HASIL TUNING PID =====")
print(f"Kp = {kp}")
print(f"Ki = {ki}")
print(f"Kd = {kd}")

print("\n===== STEP RESPONSE INFO =====")
for key, value in info.items():
    print(f"{key}: {value}")


plt.figure(figsize=(8,5))

plt.plot(
    t1,
    y1,
    '--',
    linewidth=2,
    label='Tanpa PID'
)

plt.plot(
    t2,
    y2,
    linewidth=2,
    label=f'PID (Kp={kp}, Ki={ki}, Kd={kd})'
)

plt.title("Perbandingan Respon Sistem Tanpa PID dan Dengan PID")
plt.xlabel("Waktu (s)")
plt.ylabel("Output")
plt.grid(True)
plt.legend()
plt.savefig("C:/Cruise Control PID_Yasmin/hasil grafik/comparison.png")
plt.show()