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

print(marks)
print(subjects)

sub_avg = marks.mean(axis=0)
std_avg = marks.mean(axis=1)

print("Subject wise avg:", sub_avg)
print("Student wise avg:", std_avg)