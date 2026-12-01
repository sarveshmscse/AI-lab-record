import numpy as np
sensor_data = np.array([1, 2, 3, 4, 5])
print("Sensor Data:", sensor_data)
print("Mean:", np.mean(sensor_data))
print("Standard Deviation:", np.std(sensor_data))
print("Maximum Value:", np.max(sensor_data))
print("Minimum Value:", np.min(sensor_data))
print("Sum of Values:", np.sum(sensor_data))
print("Sorted Data:", np.sort(sensor_data))
print("Unique Values:", np.unique(sensor_data))
print("Median:", np.median(sensor_data))
print("Variance:", np.var(sensor_data))
print("Shape of Data:", sensor_data.shape)
threshold = 3
above_threshold = sensor_data[sensor_data > threshold]  
print("Values Above Threshold:", above_threshold)