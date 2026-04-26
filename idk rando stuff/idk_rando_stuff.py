# maxy = [1,2,3,4,5,6,7,8,9,10,5345,13212]

# i = 0
# while i < len(maxy):
#    print(maxy[i])
#    i += 2

# print()


# for i in range(0,len(maxy),2):
#    print(maxy[i])

#Task 1
#s = [1,2,3,4,5,6,7]
#print(sum(s))
#print()
#add = 0
#for i in range(len(s)):
#    add = add + s[i]
#print(add)
#Task 2
p = [1,2,3,4,5,6,7,8,9,10]
even_count = 0
for i in range(len(p)):
    if p[i]%2 == 0:
        even_count = even_count + 1
print(f'Numbers of even numbers: {even_count}')