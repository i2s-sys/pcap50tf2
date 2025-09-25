import pandas as pd
from sklearn.model_selection import train_test_split

# 读取CSV文件
data = pd.read_csv('yourthingYTip_feature20_45iot.csv')

# 按照每个标签进行划分
train_list = []
test_list = []

# 假设你的标签列名为'label'，请根据实际情况修改
label_column = 'label'

for label in data[label_column].unique():
    label_data = data[data[label_column] == label]
    train_data, test_data = train_test_split(label_data, test_size=0.3, random_state=42)
    train_list.append(train_data)
    test_list.append(test_data)

# 合并所有标签的训练集和测试集
train = pd.concat(train_list)
test = pd.concat(test_list)

# 保存训练集和测试集到新的CSV文件
train.to_csv('45train_data.csv', index=False, header=False)
test.to_csv('45test_data.csv', index=False, header=False)

print('数据集划分完成！训练集为train_data.csv，测试集为test_data.csv')
