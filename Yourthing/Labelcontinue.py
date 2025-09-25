import pandas as pd


def adjust_labels(file_path):
    # 读取CSV文件
    df = pd.read_csv(file_path)

    # 检查最后一列是否是标签列
    label_col = df.columns[-1]

    # 获取所有标签及其数量
    label_counts = df[label_col].value_counts().sort_index()

    # 初始化一个新的标签映射
    new_label_mapping = {}
    new_label = 0

    # 遍历所有旧标签
    for old_label in label_counts.index:
        if label_counts[old_label] >= 50:
            new_label_mapping[old_label] = new_label
            new_label += 1
        else:
            # 舍弃数据条数小于100的标签
            df = df[df[label_col] != old_label]

    # 替换标签
    df[label_col] = df[label_col].map(new_label_mapping)

    # 确保所有标签从0开始连续
    missing_labels = [i for i in range(new_label) if i not in new_label_mapping.values()]
    while missing_labels:
        for missing_label in missing_labels:
            for label in sorted(new_label_mapping.keys()):
                if new_label_mapping[label] > missing_label:
                    df[label_col] = df[label_col].replace(new_label_mapping[label], missing_label)
                    new_label_mapping[label] = missing_label
                    break
        missing_labels = [i for i in range(new_label) if i not in new_label_mapping.values()]

    # 保存处理后的CSV文件
    df.to_csv('50processed_' + file_path, index=False)


# 使用示例
adjust_labels('yourthingYTip_feature50_new.csv')
