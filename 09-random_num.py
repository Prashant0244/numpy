import numpy as np

# rng = np.random.default_rng()

# print(rng.integers(1, 7))
# print(rng.integers(low=1, high=7))
# print(rng.integers(low=1, high=100, size=3))
# print(rng.integers(low=1, high=100, size=(3,2)))

# rng1 = np.random.default_rng(seed=1) ## Seed ensures reproducible random numbers (same seed = same sequence).
# print(rng1.integers(1, 100, size=5))


## Float
print(np.random.uniform())  # uniform => each have equal chance to getting selected
print(np.random.uniform(low=-1, high=1))
print(np.random.uniform(low=-1, high=1, size=3))
print(np.random.uniform(low=-1, high=1, size=(3, 2)))

np.random.seed(seed=1)
print(np.random.uniform(low=-1, high=1, size=5))


## Shuffle an array

rng = np.random.default_rng()

arr = np.arange(10)
print(arr)
rng.shuffle(arr) ## shuffle
print(arr)

fruits = np.array(['🍎', '🍌', '🥥', '🍇', '🍉', '🍍', '🍐'])
fruit = rng.choice(fruits) # anyone
print(fruit)
print(rng.choice(fruits, size=3)) # with size
print(rng.choice(fruits, size=(2,3)))