
import numpy as np
import time


def create_array():
    arr = np.random.randint(1, 100, size=(4, 5))
    print("\nGenerated Array:\n", arr)
    return arr


def indexing_slicing(arr):
    print("\nFirst Row:", arr[0])
    print("First Column:", arr[:, 0])
    print("Subarray (2x2):\n", arr[1:3, 1:3])


def math_operations(arr):
    print("\nSum:", np.sum(arr))
    print("Mean:", np.mean(arr))
    print("Max:", np.max(arr))
    print("Min:", np.min(arr))


def axis_operations(arr):
    print("\nColumn-wise Sum:", np.sum(arr, axis=0))
    print("Row-wise Mean:", np.mean(arr, axis=1))


def reshape_array(arr):
    reshaped = arr.reshape(5, 4)
    print("\nReshaped Array (5x4):\n", reshaped)
    return reshaped


def broadcasting(arr):
    print("\nBroadcasting (+10):\n", arr + 10)


def save_load(arr):
    np.save("data.npy", arr)
    loaded = np.load("data.npy")
    print("\nLoaded Array:\n", loaded)


def performance_test():
    size = 1000000

    
    start = time.time()
    py_list = list(range(size))
    py_result = [x * 2 for x in py_list]
    print("\nPython List Time:", time.time() - start)

    
    start = time.time()
    np_array = np.arange(size)
    np_result = np_array * 2
    print("NumPy Time:", time.time() - start)


if __name__ == "__main__":
    arr = create_array()
    indexing_slicing(arr)
    math_operations(arr)
    axis_operations(arr)
    reshape_array(arr)
    broadcasting(arr)
    save_load(arr)
    performance_test()