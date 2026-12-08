import os
import csv
from rtableau import Decider

decider_path = os.environ['DECIDE_PROVABILITY']
with Decider(decider_path, timeout=10) as d:
    with open('theorems.csv') as f:
        reader = csv.reader(f)
        for row in reader:
            label = row[0]
            sentence = row[1]
            print(label)
            print(sentence)
            is_theorem = d.closed(sentence)
            assert is_theorem
            print('')
