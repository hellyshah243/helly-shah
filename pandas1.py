import pandas as pd 

s=pd.Series([1,2,3,4,5])
print(s)
import pandas as pd 
s=pd.Series([1,2,3,4,5],index=['a','b','c','d'])
print(s)
print(s['a'])
print(s[0])
#loc
print(s.loc['c'])
#iloc
print(s.iloc[2])
print("at",s.at['c'])
print("iat",s.iat[2])
#label based
print(s[['a','c']])
print(s['a':'c'])
#print boolean
print(s[s>3])