# 房价预测数据分析实验报告

## 1. 项目简介

本实验旨在从众多可能的影响因子中挑选出最能预测房价的特征，并对数据进行分析与可视化，为后续建模提供依据。

数据集路径：`data/train.csv`，包含房屋的数值型特征、类别型特征以及房价（SalePrice）。

## 2. 数据概览

样本数与特征数: (1460, 81)

缺失值统计: {'LotFrontage': 259, 'Alley': 1369, 'MasVnrType': 872, 'MasVnrArea': 8, 'BsmtQual': 37, 'BsmtCond': 37, 'BsmtExposure': 38, 'BsmtFinType1': 37, 'BsmtFinType2': 38, 'Electrical': 1, 'FireplaceQu': 690, 'GarageType': 81, 'GarageYrBlt': 81, 'GarageFinish': 81, 'GarageQual': 81, 'GarageCond': 81, 'PoolQC': 1453, 'Fence': 1179, 'MiscFeature': 1406}

## 3. 房价分布

使用直方图观察房价分布情况：

![SalePrice Distribution](output/saleprice_hist.png)

## 4. 数值型特征与房价相关性

Top 10 numeric features correlated with SalePrice:

SalePrice       1.000000
OverallQual     0.790982
GrLivArea       0.708624
GarageCars      0.640409
GarageArea      0.623431
TotalBsmtSF     0.613581
1stFlrSF        0.605852
FullBath        0.560664
TotRmsAbvGrd    0.533723
YearBuilt       0.522897

### OverallQual vs SalePrice

![OverallQual vs SalePrice](output/OverallQual_vs_saleprice.png)

### GrLivArea vs SalePrice

![GrLivArea vs SalePrice](output/GrLivArea_vs_saleprice.png)

### GarageCars vs SalePrice

![GarageCars vs SalePrice](output/GarageCars_vs_saleprice.png)

### GarageArea vs SalePrice

![GarageArea vs SalePrice](output/GarageArea_vs_saleprice.png)

### TotalBsmtSF vs SalePrice

![TotalBsmtSF vs SalePrice](output/TotalBsmtSF_vs_saleprice.png)

## 5. 类别型特征与房价关系

### MSZoning vs SalePrice

![MSZoning vs SalePrice](output/MSZoning_boxplot.png)

### Street vs SalePrice

![Street vs SalePrice](output/Street_boxplot.png)

## 6. 总结

1. 数据初步清洗和概览完成

2. 数值型和类别型特征均已可视化

3. 房价呈右偏分布，存在部分异常值

4. 相关性分析帮助挑选重要预测特征

### 后续工作

- 对缺失值进行填充或剔除

- 对房价进行必要变换（如对数化）

- 构建回归模型进行房价预测，并评估模型性能

