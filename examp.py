import matplotlib.pyplot as plt

time = [1, 2, 3, 4, 5]

smoke = [1700, 1750, 1800, 1820, 1840]
methane = [850, 880, 900, 910, 920]
co = [540, 560, 590, 600, 610]
air = [1200, 1250, 1280, 1300, 1320]

def normalize(values, max_val):
    return [(v / max_val) * 100 for v in values]

plt.figure()
plt.plot(time, normalize(smoke, 3000), label="Smoke")
plt.plot(time, normalize(methane, 2000), label="Methane")
plt.plot(time, normalize(co, 1000), label="CO")
plt.plot(time, normalize(air, 2000), label="Air Quality")

plt.ylim(0, 100)
plt.xlabel("Time")
plt.ylabel("Normalized Value (0–100)")
plt.title("Air Quality Trends (Stock-Style Graph)")
plt.legend()
plt.show()
