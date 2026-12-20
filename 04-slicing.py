import numpy as np

array = np.array([[1, 2, 3, 4], 
                  [5, 6, 7, 8], 
                  [9, 10, 11, 12], 
                  [13, 14, 15, 16]])

### 2d-array
## array[rows, columns]
## [start:end:step, start:end:ste]

print(array[0:4])
print()
print(array[2:4])

print()
print(array[1:4:2])
print()
print(array[::2])
print()
print(array[1:])
print()
print(array[::-1])

print(array[2, 2])
print(array[:2, 0])
print(array[:, -1])
print(array[:, -2])
print(array[:, :3])
print(array[:, 1:4])
print(array[:, ::2])
print(array[:,1::2])
print(array[:,::-1])
print(array[:,::-2])
print(array[0:2,:])
print(array[0:2,:2])
print(array[0:2,2:])
print(array[2:4, 0:2])
print(array[2:, :])


### 3d-array
## array[layers, rows, columns]
## [start:end:step, start:end:step, start:end:step]

arr = np.arange(15)
arr_3d = arr.reshape(3,1,5)
print(arr_3d)
# [[[ 0  1  2  3  4]]
#  [[ 5  6  7  8  9]]
#  [[10 11 12 13 14]]]

print(arr_3d[:,:,3])
print(arr_3d[:,:,:3])
print(arr_3d[:,:,3])
print(arr_3d[1:, :, 1:3])
print(arr_3d[1,0,1])
print(arr_3d[:,:,::-1])
print(arr_3d[-1:,:,::-1])