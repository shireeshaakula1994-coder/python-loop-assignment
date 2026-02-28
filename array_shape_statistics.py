import numpy as np
test_scores=np.array([85,90,78,92,88,76,95,82,89,91,87,84])
print("Shape:",test_scores.shape)
print("Total elements:",test_scores.size)
print("Highest score",np.max(test_scores))
print('Lowest score',np.min(test_scores))
range_value = np.max(test_scores) - np.min(test_scores)
print("Range:",range_value)