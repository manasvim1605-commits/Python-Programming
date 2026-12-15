#combining datasets-concat and merge
#Concatenating dataframes

import pandas as pd

group1 = pd.DataFrame({
    "Name": ["Swara", "Bharat"],
    "Marks": [85, 78]
})

group2 = pd.DataFrame({
    "Name": ["Charu", "Dev"],
    "Marks": [65, 95]
})

combined = pd.concat(
    [group1, group2], ignore_index=True
)

print(combined)
