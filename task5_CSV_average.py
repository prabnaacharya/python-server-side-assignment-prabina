# Task 4: Calculate average marks from a CSV file
import csv

total = 0
count = 0

with open("python-server-side-assignment-prabina-main\marks.csv","r") as file:
    reader = csv.reader(file)

    next(reader)  

    for row in reader:
        total = total + int(row[1])
        count = count + 1

average = total / count

print("Total Marks:", total)
print("Student Count:", count)
print("Average Marks:", average)