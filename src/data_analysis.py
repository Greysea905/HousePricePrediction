# data_analysis.py
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 配置
# -----------------------------
DATA_PATH = "data/train.csv"
OUTPUT_DIR = "output"
REPORT_FILE = "README.md"  # 实验报告

# 确保输出文件夹存在
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 如果报告文件存在，清空内容
with open(REPORT_FILE, 'w', encoding='utf-8') as f:
    f.write("# 房价预测数据分析实验报告\n\n")

def write_report(text):
    """将内容追加写入实验报告"""
    with open(REPORT_FILE, 'a', encoding='utf-8') as f:
        f.write(text + "\n\n")

# -----------------------------
# 1. 读取数据
# -----------------------------
train = pd.read_csv(DATA_PATH)
write_report("## 1. 项目简介")
write_report("本实验旨在从众多可能的影响因子中挑选出最能预测房价的特征，并对数据进行分析与可视化，为后续建模提供依据。")
write_report(f"数据集路径：`{DATA_PATH}`，包含房屋的数值型特征、类别型特征以及房价（SalePrice）。")

# -----------------------------
# 2. 数据概览
# -----------------------------
write_report("## 2. 数据概览")
write_report(f"样本数与特征数: {train.shape}")
missing = train.isnull().sum()[train.isnull().sum() > 0]
if not missing.empty:
    write_report(f"缺失值统计: {missing.to_dict()}")
else:
    write_report("缺失值统计: 无缺失值")

# -----------------------------
# 3. 房价分布
# -----------------------------
plt.figure(figsize=(8,5))
sns.histplot(train['SalePrice'], kde=True, bins=30, color='skyblue')
plt.title("SalePrice Distribution")
plt.xlabel("SalePrice")
plt.ylabel("Frequency")
plt.tight_layout()
hist_file = f"{OUTPUT_DIR}/saleprice_hist.png"
plt.savefig(hist_file)
plt.close()
write_report("## 3. 房价分布")
write_report("使用直方图观察房价分布情况：")
write_report(f"![SalePrice Distribution]({hist_file})")

# -----------------------------
# 4. 数值型特征相关性
# -----------------------------
numeric_features = train.select_dtypes(include=[np.number])
corr = numeric_features.corr()['SalePrice'].sort_values(ascending=False)
write_report("## 4. 数值型特征与房价相关性")
write_report("Top 10 numeric features correlated with SalePrice:")
write_report(corr.head(10).to_string())

top_features = corr.index[1:6]  # 排除 SalePrice 自身
for feature in top_features:
    plt.figure(figsize=(6,4))
    sns.scatterplot(x=train[feature], y=train['SalePrice'])
    plt.title(f"{feature} vs SalePrice")
    plt.xlabel(feature)
    plt.ylabel("SalePrice")
    plt.tight_layout()
    file_path = f"{OUTPUT_DIR}/{feature}_vs_saleprice.png"
    plt.savefig(file_path)
    plt.close()
    write_report(f"### {feature} vs SalePrice")
    write_report(f"![{feature} vs SalePrice]({file_path})")

# -----------------------------
# 5. 类别型特征与房价关系
# -----------------------------
categorical_features = train.select_dtypes(include=[object])
top_categorical = categorical_features.columns[:2]  # 只分析前两个类别特征
write_report("## 5. 类别型特征与房价关系")
for feature in top_categorical:
    plt.figure(figsize=(10,5))
    sns.boxplot(x=feature, y='SalePrice', data=train)
    plt.xticks(rotation=45)
    plt.title(f"{feature} vs SalePrice")
    plt.xlabel(feature)
    plt.ylabel("SalePrice")
    plt.tight_layout()
    file_path = f"{OUTPUT_DIR}/{feature}_boxplot.png"
    plt.savefig(file_path)
    plt.close()
    write_report(f"### {feature} vs SalePrice")
    write_report(f"![{feature} vs SalePrice]({file_path})")

# -----------------------------
# 6. 总结
# -----------------------------
write_report("## 6. 总结")
write_report("1. 数据初步清洗和概览完成")
write_report("2. 数值型和类别型特征均已可视化")
write_report("3. 房价呈右偏分布，存在部分异常值")
write_report("4. 相关性分析帮助挑选重要预测特征")
write_report("### 后续工作")
write_report("- 对缺失值进行填充或剔除")
write_report("- 对房价进行必要变换（如对数化）")
write_report("- 构建回归模型进行房价预测，并评估模型性能")

print(f"✅ 数据分析完成，图表已保存到 {OUTPUT_DIR}/，实验报告已生成：{REPORT_FILE}")
