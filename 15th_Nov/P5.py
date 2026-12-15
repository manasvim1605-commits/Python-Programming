
import pandas as pd

students = pd.DataFrame({
    "Rno": [101, 102, 103],
    "Name": ["Manasvi", "Aarti", "Mandar"]
})

marks = pd.DataFrame({
    "Rno": [101, 102, 103],
    "Python": [78, 65, 85],
    "DSA": [87, 65, 85],
    "ADBMS": [85, 86, 96],
    "NT": [74, 64, 90]
})

result = pd.merge(
    students,
    marks,
    on="Rno"
)

print(result)
