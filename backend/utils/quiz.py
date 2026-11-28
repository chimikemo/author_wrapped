import csv

def fetch_dict_value (dict, category, key, value):
    return next((k[category]) for k in dict if k.get(key) == value)

# generates a dict with the types in types.csv
def generate_types_dict(types_csv= 'backend/quiz/types.csv'):
    types_dict = {}
    with open(types_csv, mode='r', encoding='utf-8') as file_q:
        types = csv.DictReader(file_q)
        for q in file_q:
            a = q.split(",")
            types_dict[a[0]] = {a[1].strip(): 0,
                                a[2].strip(): 0}
        print(types_dict)
    return types_dict

 # generates a dict with the types in types.csv
def generate_types_dict(types_csv):
    types_dict = {}
    with open (types_csv, mode='r', encoding='utf-8') as file_q:
        types = csv.DictReader(file_q)
        for q in file_q:
            a = q.split(",")
            types_dict[a[0]] = {a[1].strip(): 0,
                                a[2].strip(): 0}
    return types_dict


def generate_dict(questions_csv):
    result_meaning = ''
    with open(questions_csv, mode='r', encoding='utf-8') as file_a:
        reader = csv.DictReader(file_a)
        result_meaning = list(reader)
    return result_meaning


def calculate_user_result(answers, types_dict, questions_dict, result_meaning_dict):
    your_result = types_dict.copy()
    for id, value in answers.items():
        id = id[1:]
        answer_type = fetch_dict_value(questions_dict, 'type', 'id', id)
        agree = fetch_dict_value(questions_dict, 'agree', 'id', id)
        disagree = fetch_dict_value(questions_dict, 'disagree', 'id', id)
        value = int(value)
        if value >= 0:
            your_result[answer_type][agree] += int(value)
        else:
            your_result[answer_type][disagree] -= int(value)
    print(f"{your_result}")
    max_types = [max(y, key=y.get) for y in your_result.values()]
    your_type = [k for k in result_meaning_dict if set(max_types).issubset(set(k.values()))]

    return max_types, your_type

