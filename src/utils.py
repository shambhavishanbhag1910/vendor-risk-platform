import csv

def read_csv_as_dicts(path):
    with open(path,'r',encoding='utf-8') as f: return list(csv.DictReader(f))

def get_single_row(rows,key,value):
    for row in rows:
        if row.get(key)==value: return row
    return None
