# Filtering => selecting an elements from an array that match a given conditions

import numpy as np

ages = np.array([[18, 33, 29, 26, 17, 16, 30, 99], [19, 41, 25, 17, 84, 23, 39, 28]])

teenagers = ages[ages < 18]
print(teenagers)

adult = ages[(ages >= 18) & (ages < 65)]
print(adult)

seniors = ages[ages > 65]
print(seniors)

print(ages[(ages < 18) | (ages >= 65)])

even = ages[ages % 2 == 0]
print(even)

print(ages[ages % 2 != 0])

## np.where(condition, if_true, if_false) => returns array
adults = np.where(ages >= 18, ages, 0)
print(adults)

## np.where(condition) => return index of array which satisfy the condition
teen = np.where(ages < 18)
print(teen)
print(ages[teen])
