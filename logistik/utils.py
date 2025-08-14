import csv
import json


def convert_csv_file_to_json(csv_file, json_file):
    with open(csv_file, 'r') as file:
        reader = csv.DictReader(file)
        data = list(reader)

    if data:
        single_dict = data[0]
        with open(json_file, 'w') as file:
            json.dump(single_dict, file, indent=2)
    else:
        with open(json_file, 'w') as file:
            json.dump({}, file, indent=2)
