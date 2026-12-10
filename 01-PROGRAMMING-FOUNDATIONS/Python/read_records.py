try:
    with open("student_records.txt","r") as file:
        for line in file:
            print(line.strip())
except FileNotFoundError as e:
    print("File not found",e)