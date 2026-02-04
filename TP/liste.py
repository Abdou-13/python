# # n = int(input("entre un nombre entier"))
# # nbp,cpt = 0,0
# # for i in range (2,n+1,2):
# #     nbp += i
# #     cpt += 1
# # # print(f"moyenne1 = {nbp/cpt:.2f}")
# # print(f"moyenne2 =  {round (nbp/cpt,2)}")
# # print('*'*40)
# # # n = int(input("entre un entier:"))
# # for l in range (1,n+1):
# #     som_p = 0
# #     for j in range(1,l+1//2):
# #         if l % j == 0:
# #             som_p += j
# #     if som_p == l:
# #          print(f"{l}")
# # def calculate_sum(a, b):
# #     print(a + b)
# # calculate_sum(3, 5)
# T = [1,8,-7,19]
# S = 0
# mini , maxi = T[0], T[0]
# for i in range (len(T)):
#     S += T[i]
#     if T[i] < mini:
#         mini = T[i]
#     if T[i] > maxi:
#         maxi = T[i]
# print(f"somme = {S}, min = {mini}, max = {maxi}")
# t1 = [1,2,3]
# t2 = []
# for i in range (len(t1)):
#     t2.append(t1[i]*t1[i])
# print(t2)
# from random import randint as r
# N = 5
# t = []
# MAX , MIN = 100,1
# for _ in range (N):
#     t.append(r(MIN,MAX))
# print(t)
# tt = [r(MIN,MAX) for _ in range (N)]
# print(tt)
noms = ["Ndiaye","Sy","Tall","Diouf"]
ages = [20,30,22,28]
for i in range (len(noms)):
    print(f"{i} <==>  {noms[i]}")
print('============================')
for i,v in enumerate (noms):
    print(f"{i} <==> {v}")
print('============================')
for i,v in enumerate (noms,start=1):
    print(f"{i} <==> {v}")
print('============================')
for i in range (len(noms)):
    print(f"{noms[i]} a {ages[i]} ans")
print('============================')
for nom,age in zip (noms,ages):
    print(f"{nom} a {age} ans")
print('============================')
for couple in zip (noms,ages):
    print(f"{couple[0]} a {couple[1]} ans")     


  