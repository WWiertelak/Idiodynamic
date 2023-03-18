from app import summary, column_names
from matplotlib import pyplot as plt
import seaborn as sns
import numpy as np



print(summary)
print(column_names)
names = set()
columns = set()
for item in column_names:
    name, column = item.split(' - ')
    names.add(name)
    columns.add(column)
sorted_columns = ('speak', 'verbal backchannel', 'non-verbal backchannel', 'repetition', 'question', 'LRE')
sorted_names = sorted(names)
#print(names)
#print(columns)

data = []
for x in sorted_names:
    student = []
    for y in sorted_columns:
        value = summary[f'{x} - {y}'][0]
        if value == None:
            student.append(0)
        else:
            student.append(value)
    data.append(student)

data_array = np.array(data)
print(data_array)

#Print HeatMap
sns.color_palette("RdBu", 10)
sns.heatmap(data_array, xticklabels=sorted_columns, yticklabels=sorted_names, annot=True, linewidth=.5, cmap='RdBu')
plt.show()


