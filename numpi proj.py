import numpy as np

grades=np.random.randint(80,100,size=(5,5))    # random element beetwen 80 to 99 and 5rows & 5 Column
print(grades)
subject_avg=np.mean(grades,axis=0)             # o axis(subject avarage)

student_avg=np.mean(grades,axis=1)             # 1 axis (student avarage)

subject_max=np.max(grades,axis=0)              # max in o axis (subject), all row
student_min=np.min(grades,axis=1)              # min in 1 axis (student), all column

print("subject_avg:",subject_avg)              
print("student_avg:",student_avg)

print("subject_max:",subject_max)

print("student_min:",student_min)
