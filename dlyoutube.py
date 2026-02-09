name = str(input("Student Name : ")) #สร้างตัวแปร name เพื่อรับค่าชื่อนักเรียน
age = int(input("Age : ")) #สร้างตัวแปร age เพื่อรับค่าอายุ
score1 = int(input("ScoreMid : ")) #สร้างตัวแปร score1 เพื่อรับค่าคะแนนกลางภาค
score2 = int(input("ScoreFinal : ")) #สร้างตัวแปร score2 เพื่อรับค่าคะแนนปลายภาค
total = score1 + score2 #สร้างตัวแปร total เพื่อเก็บค่าผลรวมคะแนนกลางภาคและปลายภาค
print("-------------------------------")
print("Name : ",name) #แสดงผลชื่อนักเรียน
print("Age : ",age)     #แสดงผลอายุ
print("Score Total : ",total)  #แสดงผลรวมคะแนนกลางภาคและปลายภาค
print("-------------------------------")