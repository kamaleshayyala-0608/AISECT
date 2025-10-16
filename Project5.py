import numpy as np

scores = np.array([80, 75, 90, 85, 70, 95, 60, 88, 92, 78])

mean_score = np.mean(scores)
highest_score = np.max(scores)
lowest_score = np.min(scores)
std_deviation = np.std(scores)

print("Scores:", scores)
print("Mean (Average) Score:", mean_score)
print("Highest Score:", highest_score)
print("Lowest Score:", lowest_score)
print("Standard Deviation:", std_deviation)
