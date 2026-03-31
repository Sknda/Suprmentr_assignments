import time
import numpy as np

size = 1_000_000

# Python List Test
start = time.time()

py_list = list(range(size))
py_list = [x * 2 for x in py_list]   # Multiply each element by 2

end = time.time()
python_time = end - start

print("Python List Time:", round(python_time, 4), "seconds")


# NumPy Array Test
start = time.time()

np_array = np.arange(size)
np_array = np_array * 2   # Vectorized multiplication

end = time.time()
numpy_time = end - start

print("NumPy Array Time:", round(numpy_time, 4), "seconds")