import matplotlib.pyplot as plt
import pandas as pd
import numpy as numpy

data = {

'StudentID': [1, 2, 3, 4, 5, 6, 7, 8],

'Department': ['IT', 'CSE', 'IT', 'ECE',
'CSE', 'IT', 'ECE', 'CSE'],

'StudyHours': [2, 4, 3, 1, 5, 4, 2, 6],

'Attendance': [75, 90, 82, 60, 95, 88, 70,
98],

'AssignmentScore': [65, 85, 75, 50, 92, 80,
62, 96],

'Marks': [58, 82, 70, 45, 90, 78, 55, 94]

}

df = pd.DataFrame(data)

print(df)

print(df.head())

print('Shape:', df.shape)

print(df.info())

print('Missing values:\n', df.isnull().sum())

print('Duplicates:', df.duplicated().sum())

print(df.describe())


plt.figure(figsize=(6, 4))

plt.hist(df['Marks'], bins=5, edgecolor='black')

plt.title('Distribution of Student Marks')

plt.xlabel('Marks'); plt.ylabel('Students')

plt.show()

print(df.groupby('Department')['Marks'].mean())

print(df[['StudyHours', 'Attendance',

'AssignmentScore', 'Marks']].corr())

print(df.groupby('Department')['Marks']

.agg(['count', 'mean', 'median']))

