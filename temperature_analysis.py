#Task:1 create_array
import numpy as np
temps_celsius=np.array([22,25,28,24,26])
F=temps_celsius*1.8+32
print("Celsius:",temps_celsius)
print("Fahrenheit:",F)
print("Average Fahrenheit:",np.round(np.mean(F),1))
print("\n-----------------------------\n")

#Task:2 array_shape & statistics
test_scores=np.array([85,90,78,92,88,76,95,82,89,91,87,84])
print("Shape:",test_scores.shape)
print("Total elements:",test_scores.size)
print("Highest score:",np.max(test_scores))
print('Lowest score:',np.min(test_scores))
range_value = np.max(test_scores) - np.min(test_scores)
print("Range:",range_value)
print("\n-----------------------------\n")

#Task:3 performance_comparsion
#create data
import time
numpy_array=np.arange(1,50001)
python_list=list(range(1,50001))
#python timing
python_start= time.time()
python_sum=sum(python_list)
python_time= time.time()-python_start
#Numpy timing
numpy_start=time.time()
numpy_sum=np.sum(numpy_array)
numpy_time=time.time()-numpy_start
#speed calculation
speed=python_time/numpy_time
print("Python sum:",python_sum)
print("Numpy sum:",numpy_sum)
print("Python Time:",format(python_time,".4f"),"Seconds")
print("numpy Time:",format(numpy_time,".4f"),"Seconds")
print("Numpy is",round(speed,2),"x faster")
