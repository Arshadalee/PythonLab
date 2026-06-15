import pandas as pd


s = pd.Series([10, 20, 30, 40])

print(s)

# DataFrame 2d

df=pd.DataFrame({
    'Name':['Alice', 'Bob', 'Charlie', 'David', 'Eve','arsh'],
    'Age':[25, 30, 35, 40, 45,29],
    'City':['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix','pune']
})
print(df)

#Creating a DataFrame from data

data={
    "Product": ["Laptop", "Phone", "Tablet"],
    "Price": [1000, 500, 300,500]
}
df2=pd.DataFrame(data)

#from csv file
#dfcsv = pd.read_csv("sales.csv")
print("--------------------------------------------------------------------------")
print(df.head())  #it will show the first 5 rows of the DataFrame
print("--------------------------------------------------------------------------")
print(df.tail())  #it will show the last 5 rows of the DataFrame
print("--------------------------------------------------------------------------") 
print(df.describe())  #it will show the statistical summary of the DataFrame

#select a column
print(df['Name'])  #it will show the Name column of the DataFrame