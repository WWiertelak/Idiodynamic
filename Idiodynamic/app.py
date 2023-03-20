import pandas as pd
import numpy as np
from sklearn import linear_model

#READ ME---------------------------------------------------
#Format for columnt name is 'NAME_OF_STUDENT - NAME_OF_COLUMN'
#Format for event is 'True'

#Settings -------------------------------------------------
k = 5 # Time[s] to examine before event
file_name = 'results_ALL_no_min' #Choose a file name

#SCRIPT---------------------------------------------------------------------------------------------------------------

#Data import
path_name = f'/Users/wojciechwiertelak/python/Idiodynamic/Data/{file_name}.xlsx'
db = pd.read_excel(path_name, engine ='openpyxl') 

#Data Clean
db = db.drop_duplicates(subset='Time').reset_index()
db['Time'] = [i for i in range(len(db['Time']))]
db['Time'].astype('int')

#Function to get sample of idiodynamic data before events
def sample(database, column, student):
    sample_data = []             #List of lists from events
    i = 0
    for row in database[f'{student} - {column}']:
        i += 1
        if row == True:
            event = []        #List of Idiodynamic value before event
            for a in range(k):
                if (i-a-1) >= 0:
                   event.append(database[student +' - Idiodynamic'][i-a-1])
            sample_data.append(list(reversed(event)))

    
    return sample_data


#Function to get statistic for each event for column
def stat_of_column(database, column, student):
    stat = {}
    id = 0
    for event in sample(database, column, student):
        id += 1               #ID of event
        mean = np.mean(event) #The average for idodynamic score from event
        std = np.std(event)   #Standard deviation 
        min = np.min(event)   #Minimal score
        max = np.max(event)   #Maximium score
        amp = max-min         #Amplitude 
        tendency = event[-1] - event[0] #Tendency last idodynamic score from event minus first score
        tendency_slope = regression(event) #'a' value from 'y = ax+b' Linear Regression model (positive int is inccreasing tendency)
        event_dic = {
            'Mean: ':mean,
            'Std: ':std,
            'Min: ':min,
            'Max: ':max,
            'Amp: ':amp,
            'Tendency: ':tendency,
            'Tendency slope: ':tendency_slope
                   }
        stat[id] = event_dic
    return stat

#Linear regression to find tendency
def regression(sample):
    model = linear_model.LinearRegression()
    X = np.array(range(len(sample)))
    X = X.reshape(-1,1)
    y = np.array(sample)
    model.fit(X, y)
    return model.coef_



column_names = [x for x in list(db.columns[2:]) if 'Idiodynamic' not in str(x)]  #Find columns name
summary = {}
summary['STATS'] = ['Mean:', 'Std:', 'Min:', 'Max:', 'Amp:', 'Tendency:', 'Tendency slope:', 'Number of event:']
for column_name in column_names:
    number_of_event = 0
    summary[column_name] = []
    student, column = column_name.split(' - ')
    column_stat = stat_of_column(db, column, student)
    column_stat_summary = {
            'Mean: ':[],
            'Std: ':[],
            'Min: ':[],
            'Max: ':[],
            'Amp: ':[],
            'Tendency: ':[],
            'Tendency slope: ':[]
            }
    for event in column_stat.values():
        number_of_event += 1
        for key, value in event.items():
            column_stat_summary[key].append(value)

    for stat in column_stat_summary.keys():
        if column_stat_summary[stat]:
           summary[column_name].append(np.mean(column_stat_summary[stat]))
        else:
            summary[column_name].append(None)
    print(column_stat_summary)
    summary[column_name].append(number_of_event)

#print(summary)

#Print to excel
result = pd.DataFrame.from_dict(summary)
result.to_excel(f'/Users/wojciechwiertelak/python/Idiodynamic/Data/{file_name}_RESULT_sec_{k}.xlsx')

#print(column_names)



#print(sample(db, 'question', 'MAJA'))

        




  
