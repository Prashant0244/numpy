# Aggregate function => summarize data and typically return a single value

import numpy as np

array = np.array([[1, 2, 3, 4, 5], 
                  [6, 7, 8, 9, 10]])

print(np.min(array))
print(np.max(array))
print(np.sum(array))
print(np.mean(array))
print(np.median(array))
print(np.std(array))
print(np.var(array))
print(np.argmin(array))   # index of min
print(np.argmax(array))   # index of max

print(np.sum(array, axis=0))  # sum of column values
print(np.sum(array, axis=1))  # sum of row values
