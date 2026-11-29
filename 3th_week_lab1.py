
with open('students.txt', 'w', encoding='utf-8') as file:
    file.write("101|Ahmad|Software Engineering\n")
    file.write("102|Sara|Information Systems\n")
    file.write("103|Ali|Computer Science\n")
    file.write("104|Zainab|Information Technology\n")
    file.write("105|Omar|Software Engineering\n")

print("file made successfully and records were added")

try:
    with open('students.txt', 'r', encoding='utf-8') as file:
        total_records = 0
        print("\nList of all students")
        for line in file:
            clean_line = line.rstrip('\n')
            print(clean_line)
            total_records += 1
        print(f"all existing records {total_records}")
except FileNotFoundError:
    print("error, the file of students did not found")

with open('students.txt', 'a', encoding='utf-8') as file:
    file.write("106|Maryamp|Computer Science\n")
print("\nnew file added at the end")

search_id = "103"
found = False

try:
    with open('students.txt', 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.rstrip('\n').split('|')
            if parts[0] == search_id:
                print(f"\nstudent found: Name: {parts[1]}، Faculty: {parts[2]}")
                found = True
                break
        if not found:
            print(f"\n {search_id} not found with ID.")
except FileNotFoundError:
    print("error, file note exist")