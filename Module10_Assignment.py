import pandas as pd
import numpy as np

# Load the dataset and write code to demonstrate the following Pandas functions:
# Melt, Pivot, Aggregation, Groupby, Iteration

diabetes_data = pd.read_csv('diabetic_data.csv')
print(diabetes_data.columns)

## Melt
# This function will unpivot the gender and age columns, using patient_nbr as an identifier variable.
# Doing this lets you transform the data to a longer format which can be useful.

melted_diabetes_data = pd.melt(diabetes_data, id_vars=['patient_nbr'], value_vars=['gender', 'age'])
print("\nExample using Melt:\n", melted_diabetes_data)

## Pivot
# This function will reshape the data to have encounter_id as the index, weight as columns, and number_diagnoses as values.
# To more easily illustrate the pivot function, I created a data subset with the encounter_id, weight, and number_diagnoses columns, then 
# cleaned the weight column by taking out the '?' entries and dropping NaN values. 

data = diabetes_data.where(diabetes_data['weight'] != '?')[['encounter_id', 'weight', 'number_diagnoses']].dropna()
pivot_diabetes_data = data.pivot(index='encounter_id', columns=['weight'], values='number_diagnoses')
print("\nExample using Pivot:\n", pivot_diabetes_data.head(20))

## Aggregation
# The agg() function uses one or more operation / function to aggregate data over a specific axis of the DataFrame.
# In this example I am going to make a cleaned subset of the original dataframe with only the columns gender, weight, age, time_in_hospital, and num_lab_procedures.
# Then I use the agg function to calculate the mean and standard deviation for the time_in_hospital and num_lab_procedures columns.

agg_data = diabetes_data.where(diabetes_data['weight'] != '?')[['gender', 'weight', 'age', 'time_in_hospital', 'num_lab_procedures']].dropna()
aggregated_data = agg_data.agg({'time_in_hospital': ['mean', 'std'], 'num_lab_procedures': ['mean', 'std']})
print("\nExample using agg() function:\n", aggregated_data)

# Groupby
# Aggregation can also be performed using the groupby() function. This function groups the data based on one or more columns.
# From there, an operation can be performed on the grouped data. In this example I take a subset of the cleaned agg_data dataframe from above,
# group by age, and then calculate the mean for each column.

data_of_interest = agg_data[['gender', 'time_in_hospital', 'num_lab_procedures']]
grouped_data = data_of_interest.groupby('gender').mean()
print("\nExample using Groupby:\n", grouped_data)

# You can also combine agg and groupby to perform multiple operations on grouped data. In this example I group by gender and then 
# calculate mean, max, and the standard deviation for num_lab_procedures.

final_agg_data = data_of_interest.groupby('gender').agg(
    mean=('num_lab_procedures', 'mean'),
    max=('num_lab_procedures', 'max'),
    std=('num_lab_procedures', 'std')
)

print("\nExample using both Groupby and Aggregation:\n", final_agg_data)

## Iteration
# Using iteration lets you loop through each row or column of a DataFrame. In this example I made a subset of the diabetes_data dataframe with the
# patient_nbr, age, and time_in_hospital columns. Then I used iterrows() to loop through each row, convert time in hospital to week, then print
# each patient number and their time in hospital in a special print statement.

iteration_data = diabetes_data[['patient_nbr', 'age', 'time_in_hospital']].head(10)
print("\nExample using Iteration with rows:\n")
for index, row in iteration_data.iterrows():
    time_weeks = round(row['time_in_hospital'] / 7, 2)
    print(f"Patient #: {row['patient_nbr']}, Hospital Time (weeks): {time_weeks}")

# Iteration can also be done over columns using the items() function. In this example I took a subset of the iteration_data dataframe and looped
# through each column, printing the column name and the values in that column in a special print statement.

print("\nExample using Iteration with columns:\n")
column_iteration_data = iteration_data[0:5] #Taking only first 5 rows for easier viewing
for key, value in iteration_data.items():
    print(f"{key}", f"\n{value}")