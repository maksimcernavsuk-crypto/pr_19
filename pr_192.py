import pandas as pd 

fname="trains.csv"
df=pd.read_csv(fname,sep=',',encoding='cp1251')

route=input("Введіть маршрут:")
result=df[df["route"]==route]

if result.empty:
    print("Потягів не знайдено")
else:
    print(result)

result.to_csv("search.csv", index=False)
print("Результати збережено у файл search.csv")