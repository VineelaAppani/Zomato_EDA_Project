#Installing Matplotlib & Seaborn library
#Importing all required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
#Loading the Dataset
df=pd.read_csv("zomato_data.csv")
print(df.head())
# Total no. of rows and columns
print(df.shape)
# Information
print(df.info())
#descrptive analysis on numeric values
print(df.describe(include='all'))
# data cleaning and preparation
#1 Convert the rate column to a numeric data type:
def handleRate(value):
    value=str(value).split('/')
    value=value[0]
    return float(value)
df['Rate']=df['Rate'].apply(handleRate)
print(df.head(5))
# Information : to view the change of rate datatype 
print(df.info())
#2 Standardize Column Names:
df.columns=df.columns.str.lower()
print(df.info())
#to view only the columns
print(df.columns)
#3 Rename the Cost Column:
df.rename(
    columns={'approx_cost(for two people)':'approx_cost'},
    inplace=True
)
print(df.columns)
#4 Check for Missing Values and Duplicate Records:
print("Missing Values: \n",df.isnull().sum())
print("Duplicate Rows: ", df.duplicated().sum())
#Exploratory Data Anlaysis:
#1) How many customer votes has each restaurant type received?
grouped_data=df.groupby('listed_in(type)')['votes'].sum()
print(grouped_data)
#2)How many restaurants offer table booking?
result=df['book_table'].value_counts()
print(result)
result.plot.pie(autopct='%1.1f%%')
plt.title('Table Booking Availability')
#plt.show()
#3) Which five restaurants have the highest number of votes?
top5=df.nlargest(5,'votes')
print(top5[['restaurant name','votes']])
top5.plot.barh(x='restaurant name',y='votes',legend='False')
plt.show()
#4) Is there a relationship b/w restaurant ratings and customer?
plt.scatter(df['rate'],df['votes'])
plt.xlabel("Rating")
plt.ylabel("Votes")
plt.show()
#5) what is the avg rating for each restaurant type?
result=df.groupby('listed_in(type)')['rate'].mean()
print(result.sort_values(ascending=False))
#6) What type of restaurant do the majority of customers order from?
sns.countplot(x=df['listed_in(type)'])
plt.xlabel("Type of Restaurant")
plt.ylabel("Count of Restaurants")
plt.show()
#7) What ratings do restaurants most commonly receive?
plt.hist(df['rate'],bins=10)
plt.title("Rating Distribution")
plt.show()
#8) Which restaurant type has the highest avg cost for two people?
result=df.groupby('listed_in(type)')['approx_cost'].mean()
result.sort_values(ascending=False)
print(result)
#9) which order mode-online or offline-gets better ratings?
sns.boxplot(x='online_order',y='rate',data=df)
plt.show() 
#10)Which restaurant types have more offline-ordering records?
pivot_table=df.pivot_table(
    index='listed_in(type)',
    columns='online_order',
    aggfunc='size',
    fill_value=0
)
print(pivot_table)
sns.heatmap(
    pivot_table,annot=True,cmap='YlGnBu',fmt='d'
)
plt.title("Heatmap")
plt.xlabel("Online Order")
plt.ylabel("Listed In (Type)")
plt.show()