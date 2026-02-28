import time
import numpy as np
#create data
numpy_array=np.arange(1,50001)
python_list=list(range(1,50001))
#python
python_start=time.time()
python_sum=sum(python_list)
python_time=time.time()-python_start
print("Python sum:",python_sum)
#Numpy
numpy_start=time.time()
numpy_sum=np.sum(numpy_array)
numpy_time=time.time()-numpy_start
print("Numpy sum:",numpy_sum)
#Results
print("Python Time:", round(python_time,6),"Seconds")
print("numpy Time:", round(numpy_time,6),"Seconds")
speed=python_time/numpy_time
print("Numpy is",round(speed,2),"x faster")