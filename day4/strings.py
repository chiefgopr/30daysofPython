##day4
#task3
company='Coding For All'
#4
print(company)
#5
print(len(company))
#6
print(company.upper())
#7
print(company.lower())
print(company.capitalize())
print(company.swapcase())
print(company.title())
#task9
print(company[7:])
#task10
print(company.find('Coding'))
#task11
print(company.replace('Coding','Python'))
#task13
print(company.split())
#task14
string1='Facebook,Google,Microsoft'
print(string1.split(','))
#task15
print(company[0])
#task16
print(company[-1])
#task17
print(company[9])
#task18
for i in range(len(company.split())):
    print(company.split()[i][0], end='')
print('')
#task20
print(company.index('C'))
#task21
print(company.rfind('I'))
#task22
string2='You cannot end a sentence with because because because is a conjunction'
print(string2.replace('because',''))
print(company.split()[0] is 'Coding')
print(company.split()[-1] is 'coding')
string3='   Coding For All      '
print(string3.strip())

list1=['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
result='# '.join(list1)
print(result)
