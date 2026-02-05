import numpy as np 
# x=np.arange(1,49).reshape(4,4,3)
# ans1=np.sum(x,axis=0)
# print(ans1)

# ans2=np.sum(x,axis=1)
# print(ans2)
# ans3=np.sum(x,axis=2)
# print(ans3)

# x=np.arange(1,21)
# x[x%3==0]=-1
# print(x)

# x[x%5==0]=100
# print(x)

# A=np.array([[1,2,3
#              4,5,6
#              7,8,9]])
# B=np.array([10,20,30])

# x=np.sum(A+B)
# print(x)

# a=np.arange(1,26).reshape(5,5)

# print(a[2:3])

# print(a[4:])

# print(a[::4,::4])

# x=np.array([[10,20,30,
#             40,50,60,
#              70,80,90]])
# ans1=np.median(x,axis=1)
# ans2=np.std(x,axis=1)
# print(ans1)
# print(ans2)


A = np.arange(1,17).reshape(4,4)
print(A)

A[A%2==0]=0
print(A)

A[A%!=0]=0
print(A)

