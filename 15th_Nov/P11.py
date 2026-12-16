import numpy as np
import matplotlib.pyplot as plt

students = np.array(["Charu", "Bharat", "Swara", "Ashish", "Rohan"])

marks = np.array([
    [78, 85, 94, 82],
    [89, 35, 96, 79],
    [63, 65, 28, 69],
    [56, 38, 71, 63],
    [86, 69, 76, 89]
])

subjects = ["Python", "DSA", "ADBMS", "NT"]
sub_avg = marks.mean(axis=0)
std_avg = marks.mean(axis=1)
plt.plot(
    subjects,
    sub_avg,
    color="blue",
    marker="*",
    linestyle="-",
    linewidth=2,
    markersize=8
)
plt.title("Subject wise avg")
plt.xlabel("Subjects")
plt.ylabel("Avg marks")

plt.ylim(0,100)
plt.grid(True)
plt.show()