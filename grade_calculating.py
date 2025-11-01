n_type = int(input("\nใส่จำนวนกลุ่มสาระ: "))
data = {}

for i in range(n_type):

    name = input(f"\nใส่ชื่อกลุ่มสาระที่ {i+1}: ")
    credit,grade = 0,0

    print("\n** ใส่หน่วยกิตและเกรดแต่ละอัน เช่น 0.5 3.5 พิมพ์ '0 0' เมื่อเสร็จ **")

    while True:
        try:
            while True:
                print('')
                n_credit , n_grade = map(float,input(f"input {name}'s grade: ").split())

                if n_credit == 0 and n_grade == 0:
                    break

                if n_credit in [0.5 , 1 , 1.5 , 2] and n_grade in [0 , 0.5 , 1 , 1.5 , 2 , 2.5 , 3 , 3.5 ,4]:
                    break

                print('\ntry again')    

        except ValueError:
            print('\ntry again')
            continue

        if n_credit == 0 and n_grade == 0:
                    break

        credit += n_credit
        grade += n_credit * n_grade
        print(f"หน่วยกิต = {credit} , เกรดรวม = {grade} (total)")

    data[name] = {'credit':credit,'grade':grade}
    

total_credit,total_grade = 0,0

print('')

for i in data:
     each_credit = data[i]['credit']
     each_grade = data[i]['grade'] / each_credit
     total_credit += each_credit
     total_grade += data[i]['grade']

     print(f"{i}: หน่วยกิต = {each_credit}, เกรด = {each_grade:.2f}")
     print('===================================')

print(f"\nหน่วยกิตทั้งหมดคือ {total_credit} GPAX = {(total_grade/total_credit):.2f}")