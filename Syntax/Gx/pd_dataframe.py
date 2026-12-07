import pandas as pd

data = {
    'Student': ["Sok", "Sao", "Sey", "Seth"],
    'avg': [65, 78, 100, 29]
}
data = pd.DataFrame(data, index = ['A', 'B', 'C', "D"])
print(data)
print(data['Student']['A'])

print(data['avg']["D"])