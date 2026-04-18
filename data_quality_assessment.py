import pandas as pd
import numpy as np

df = pd.read_csv(r'C:\Users\james\Desktop\IOM209\restaurant_sales_data.csv')

print('=== 数据质量深度评估 ===')
print()

# 1. 缺失值模式分析
print('1. 缺失值模式分析')
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(2)
missing_df = pd.DataFrame({'缺失数量': missing, '缺失比例%': missing_pct})
missing_df = missing_df[missing_df['缺失数量'] > 0].sort_values('缺失比例%', ascending=False)
print(missing_df)
print()

# 2. 缺失值关联分析
print('2. 缺失值关联分析（同时缺失的字段）')
df_missing = df[['Item', 'Price', 'Quantity', 'Order Total', 'Payment Method']]
print(df_missing.isnull().sum())
print()

# 检查缺失模式
print('缺失模式示例:')
print(df[df['Item'].isnull()][['Category', 'Item', 'Price', 'Quantity', 'Order Total']].head(10))
print()

# 3. 类别与缺失值关系
print('3. 按类别查看缺失Item的情况')
item_missing_by_cat = df[df['Item'].isnull()]['Category'].value_counts()
print(item_missing_by_cat)
print()

# 4. 价格与商品名称的对应关系
print('4. 价格-商品对应关系（用于填充缺失Item）')
price_item_map = df.dropna(subset=['Item', 'Price']).groupby(['Category', 'Price'])['Item'].apply(lambda x: x.mode()[0] if len(x.mode()) > 0 else x.iloc[0]).reset_index()
print(price_item_map.head(20))
print()

# 5. 检查重复订单
print('5. 重复订单检查')
duplicates = df[df.duplicated(subset=['Order ID'], keep=False)]
print(f'重复Order ID数量: {len(duplicates)}')
if len(duplicates) > 0:
    print(duplicates.head(10))
print()

# 6. 数据一致性检查
print('6. 数据一致性检查')
# 检查Category和Item的对应关系
cat_item_check = df.dropna(subset=['Item']).groupby('Category')['Item'].nunique()
print('每个类别的商品种类数:')
print(cat_item_check)
print()

# 检查异常价格
print('7. 价格分布（按类别）')
price_by_cat = df.groupby('Category')['Price'].agg(['min', 'max', 'mean', 'count'])
print(price_by_cat)
