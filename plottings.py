import matplotlib.pyplot as plt
import numpy as np

x = [81,81,80,80,80,80,78,78,78,77,77,75,75,74,74,74,73,72,72,71,71,71,
71,70,70, 70,70,68,68,68,68,68,67,67,67,66,66,65,65,65,65,64,64,64,
64,64,64,63,63,63,63,62,62,62,62,62,61,61,61,60,60,59,59,59,59,59,
59,59,59,58,58,57,57,56,56,55,54,54,54,54,54,53,53,52,52,52,52,52,
51,50,49,48,46,45,44,43,43,43,42,41]

p = ['NO', 'NO', 'YES', 'YES', 'NO', 'YES', 'NO', 'NO', 'YES', 'NO',
     'YES', 'NO', 'NO', 'YES', 'YES', 'YES', 'YES', 'NO', 'YES', 'YES']

print(np.unique(x, return_counts=True))
print(np.histogram(x, bins=5, range=(40, 85)))

print(np.unique(p, return_counts=True))


value = ['NO', 'YES']
freq = [9, 11]

plt.bar(value, freq)
plt.show()