import matplotlib.pyplot as plt
import numpy as np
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

plt.plot(subjects, marks[0], marker="o", label="Charu")
plt.plot(subjects, marks[1], marker="s", label="Bharat")
plt.plot(subjects, marks[2], marker="^", label="Swara")
plt.plot(subjects, marks[3], marker="d", label="Ashish")
plt.plot(subjects, marks[4], marker="p", label="Rohan")

plt.title("Subject wise student performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.legend()
plt.grid(True)

plt.ylim(0, 100)
plt.show()