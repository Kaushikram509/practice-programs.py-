#1>converting string input to set using set()
s1 = input()
s2 = input()
str1 = set(s1)
str2 = set(s2)
print(str1&str2)


#2>char count using dynamic input
s1 = input()
s2 = input()
res = ""
for ch in s1:
    for ch1 in s2:
        if(ch == ch1 and ch not in res):
            res += ch
print( res )


#3>Sum of all the numbers present in a string form
s =  input()
t=0
for ch in s:           
    if ch.isdigit():
        t +=int(ch)
print(t)


#4>counting vowels and consonents in a string
s = input()
vowels = ['a','e','i','o','u']
v1 = []
c1 = []

for ch in s:
    if(ch in vowels):
        v1 += ch
    else:
        c1 += ch

print("count of vowels:",len(v1))
print("count of consonents:",len(c1))



#5>reversing the words using slicing
s = input()
for ch in s:
    s1 = s[::-1]
print(s1)



#6>without slicing reversing words
s = input()
words = s.split()
res = []
for i in words:
    rev = ""
    for j in i:
        rev =  j + rev
    res.append(rev)
print(" ".join(res))
