import numpy as np
import pandas as pd
import json

fname="tetraedr.json"
data = pd.read_json(fname)

A = np.array(data['A'])
B = np.array(data['B'])
C = np.array(data['C'])
D = np.array(data['D'])

V=abs(np.dot(A-D, np.cross(B-D, C-D)))/6

with open("volume.json", "w") as f:
    json.dump({"Volume": V}, f, indent=4)

print("Об'єм тетраедра:", V)
print("Результат збережено у файл volume.json")