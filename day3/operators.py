#task1
age=20
#task2
height=178
#task3
cnumber=(1 + 1j)
#task4
base2=input('Enter base:')
height2=input('Enter height:')
areaoft=(int(base2)*int(height2))/2
print('The area of the triangle is',areaoft)
#task 5
a=input('Side a')
b=input('Side b')
c=input('Side c')
perimeter=int(a)+int(b)+int(c)
print('The perimeter of the triangle is', perimeter)
##task6
lenght=int(input('lenght of a rectangle'))
height_of_r=int(input('height of a rectangle'))
area_of_r=lenght*height_of_r
perimeter_of_r=2*(lenght+height_of_r)
print('area of a rectangle is',area_of_r,'perimeter of a rectangle',perimeter_of_r)
##task7
##task8
x=0
y=2*x-2
##slope
x2=1
y2=2*x2-2
slope=y2-y
#y_intercept
y_intercept=2*0-2
#x_intercept
x_intercept=0/2+1
#task9
y1=2
y2=10
x1=2
x2=6
m= (y2-y1)/(x2-x1)
distance=(((y1-y2)**2)+((x1-x2)**2))**(1/2)
if m==slope:
    print('same slope')
else:
    print('different')
#task11
y=(x**2)+6*x+9
x=1
print(y)
x=2
y=(x**2)+6*x+9
print(y)
x=-3
y=(x**2)+6*x+9
print(y)
#task12
if len('dragon')>len('python'):
    print('True')
else:
    print('False')
#task13
if 'on' in 'pyhton' and 'dragon':
    print('True')
#task14
if 'jargon' in 'I hope this course is not full of jargon':
    print('True')
#task15
if 'on' in 'pyhton' and 'dragon':
    print('False')
#task16
len1=float(len('python'))
len1=str(len1)
#task17
n=6
if n%2==0:
    print('even')
#task18
if 7//3 == int(2.7):
    print('true')
else:
    print('False')
#task19
#task23
for j in range(1,6):
    print()
    for i in range(-1,4):
        print(j**abs(i),' ',end='')


