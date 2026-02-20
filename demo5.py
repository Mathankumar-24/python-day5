# def containsDuplicate(nums):
#         seen = set()
#         for num in nums:
#             return True
#         seen.add(num)
#         return False
# print(containsDuplicate([1,2,3,1]))

# class Solution:
#     def isPowerOfFour(self, n: int):
#         if n <= 0:
#             return False
        
#         while n % 4 == 0:
#             n //= 4
        
#         return n == 1

#oops
# class student:
#     def details(self,name,marks):
#         if marks>40:
#             print(name,"is pass")
#         else:
#             print(name,"is fail")
# s1=student()
# s2=student()
# s1.details("mathan",45)                

# class student:
#     def __init__ (self,name,marks):
#         self.name=name
#         self.marks=marks
#     def details(self):
#         if self.marks>40:
#               print(self.name,"is pass")
#         else:
#               print(self.name,"is fail") 
# name=input("enter the name")
# marks=int(input("enter the marks"))
# s1=student(name,marks)
# s1.details()  

#celsius
class celsius:
    def __init__ (self,temp):
        self.temp=temp
    def faranheit(self):
        return (self.temp*1.8)+32
temp=int(input("enter the temp in celsius"))
c1=celsius(temp)
print("the temp in faranheit is",c1.faranheit())               
