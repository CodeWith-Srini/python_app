import csv
import os

os.chdir('D:/srinivas/python/python_app/csv')

print(os.getcwd())


# ----------delimiter
# with open('new_names.csv', 'r', newline='') as csv_file:
#     csv_reader = csv.reader(csv_file, delimiter='\t')

#     for line in csv_reader:
#         print(line)

# ----------wo delimiter
# with open('names.csv', 'r', newline='') as csv_file:
#     csv_reader = csv.reader(csv_file)

#     # for line in csv_reader:
#     #     print(line)

#     # next(csv_reader) -- to skip the first row

#     # ----------createing new file
#     with open('new_names.csv', 'w', newline='') as new_file:
#         csv_writer = csv.writer(new_file, delimiter='\t')

#         for line in csv_reader:
#             csv_writer.writerow(line)



# -------------dict 

with open('names.csv', 'r', newline='') as csv_file:
    csv_reader = csv.DictReader(csv_file)

    # for line in csv_reader:
    #     print(line)

    with open('new_names.csv', 'w', newline='') as new_file:
        field_names = ['first_name', 'email']
        csv_writer = csv.DictWriter(new_file, fieldnames=field_names, delimiter='\t')

        csv_writer.writeheader()

        for line in csv_reader:
            del line['last_name']
            csv_writer.writerow(line)