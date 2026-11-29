import csv

headers = ['student_id', 'name', 'midterm', 'final']
rows = [
    ['101', 'Ahmad Khan', '40', '45'],
    ['102', 'Sara, Jr.', '35', '38'],
    ['103', 'Ali Jan', '25', '28'],
    ['104', 'Zainab Omid', '45', '48'],
    ['105', 'Omar Sadiqi', '30', '32']
]

with open('students.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    writer.writerows(rows)

print(" File of CSV created for marks ")


passing_threshold = 70
results_data = []

try:
    with open('students.csv', 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        print("\n students above the level of success")
        for row in reader:
            mid = int(row['midterm'])
            fin = int(row['final'])
            total_score = mid + fin

            row['total'] = str(total_score)
            results_data.append(row)

            if total_score >= passing_threshold:
                print(f"Name: {row['name']} | Total_Matks: {total_score} (passed)")

except FileNotFoundError:
    print("file not exist")

new_headers = ['student_id', 'name', 'midterm', 'final', 'total']

with open('results.csv', 'w', newline='', encoding='utf-8') as file:
    dict_writer = csv.DictWriter(file, fieldnames=new_headers)
    dict_writer.writeheader()
    dict_writer.writerows(results_data)

print("\n new file of counted marks (results.csv) created ")

