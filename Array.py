import array as arr
array_num = arr.array('i',[1,2,3,4,5,3,1,3])
print(str(array_num))
print("Number of times 3 appears:",array_num.count(3))
array_num.reverse()
print(str(array_num))