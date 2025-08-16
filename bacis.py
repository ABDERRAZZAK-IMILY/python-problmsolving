

for  i in range(101):
  if i % 2 == 0:
    print(i, end=' ')

n = 10
sum = 0
for i in range(1, n + 1):
    sum += i
print("The sum of the first", n, "natural numbers is:", sum)


word = "radar"
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")



nums = [3, 8, 2, 10, 5]
max_num = nums[0]
for n in nums:
    if n > max_num:
        max_num = n
print(max_num)  # 10
