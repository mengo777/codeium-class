# lists6 = {0,1,2,3,4}
# print(lists6[2:4],lists6[2:3])
# lists6[2:4] = 7

# lists7 = {9, 77, 13, 51, 100, 3}
# print(lists7)
# lists7.sort()
# print(lists7)
 
# lists12 = ['a', 'b', 'c', 'd', 'e', 'f']
# print(repr(lists12.pop()))
# print(lists12) 

score_list = [90,45,70,60,55]
num = 0 
for i in score_list:
    num += 1
    if i >= 60:
       print(num,"번 학생은 합격입니다") 

    else : 
        print(num,"번 학생은 불합격입니다")