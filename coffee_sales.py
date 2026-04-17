import pandas as pd
import numpy as np

data = pd.read_csv("Coffee_sales.csv")
df = pd.DataFrame(data)


#here we will take a look into what coffee is the best seller each hour in one day and how much percent it covers
coffee_counts_hour = df.groupby("hour_of_day")['coffee_name'].value_counts() #counting how many coffees there is each hour

convertion_to_percentage= (coffee_counts_hour/ coffee_counts_hour.groupby(level=0).sum()) #every coffee we divide by sum of the whole hour so we get 0.'percentage'
convertion_to_percentage *= 100 #for some reason it didnt let me to do it in one line xD

id_of_bestsellers = convertion_to_percentage.groupby(level=0).idxmax() #searching for multi_index of every bestseller
percentage_of_bestsellers = convertion_to_percentage[id_of_bestsellers] #pulling out the values too(percentages)

print(f'...MOST SELLED DRINK EVERY HOUR IN A DAY...')
print("|   TIME   |       COFFEE       | PERCENTAGE |")

for i in id_of_bestsellers:
    print(f'  {i[0]} oclock {i[1]:^21}    {percentage_of_bestsellers[i]:.2f}%') #using it all and trying hard to do pretty formating

print("\n\n")

#here we will take a look into which day in a week is the most profitable day
#applying 'sum' to calculate all money for each weekday
weekday_profits_sums = df.groupby(by='Weekday')['money'].sum()
#calculating percentage of how much each weekday is profitable, sorting the values in descending manner and reseting the index for for loop
weekday_profits_percentage = ((weekday_profits_sums / weekday_profits_sums.sum()) * 100).sort_values(ascending=False).reset_index()

#here we are just outputing the information we got from few lines of code above
print("Weekdays sorted by percentage of total profit")
for i in weekday_profits_percentage.index:
    print(f'{i+1}# {weekday_profits_percentage.Weekday[i]} with {weekday_profits_percentage.money[i]:.2f}%')

print('\n\n')

#we managed to do a oneliner of finding the best selling product grouped by month
bestseller_each_month = df[['Monthsort','coffee_name', 'Month_name']].groupby('Monthsort').value_counts().groupby(level=0).idxmax()

#then just outputing our data out
print("      ...Bestseller by month...")
print(f'|   Month   |       Coffee       |')
print('----------------------------------')
for i in bestseller_each_month.index:
    print(f'|{bestseller_each_month[i][2]:^11}|{bestseller_each_month[i][1]:^19}')



