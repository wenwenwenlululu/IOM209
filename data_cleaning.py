import pandas as pd
import numpy as np

# 加载原始数据
df = pd.read_csv(r'C:\Users\james\Desktop\IOM209\restaurant_sales_data.csv')

print('=== 数据清洗开始 ===')
print(f'原始数据: {len(df)} 行')
print()

# 1. 转换日期格式
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')

# 2. 创建价格-商品映射字典（基于现有完整数据）
price_item_map = {}
for _, row in df.dropna(subset=['Item', 'Price', 'Category']).iterrows():
    key = (row['Category'], row['Price'])
    if key not in price_item_map:
        price_item_map[key] = row['Item']

print('价格-商品映射表:')
for key, value in sorted(price_item_map.items()):
    print(f'  {key}: {value}')
print()

# 3. 填充缺失的Item（基于Category和Price）
def fill_item(row):
    if pd.isna(row['Item']) and not pd.isna(row['Category']) and not pd.isna(row['Price']):
        key = (row['Category'], row['Price'])
        return price_item_map.get(key, row['Item'])
    return row['Item']

df['Item'] = df.apply(fill_item, axis=1)
item_filled = df['Item'].notna().sum() - (17534 - 1758)
print(f'填充Item数量: {item_filled}')

# 4. 填充缺失的Price（基于Category和Item）
item_price_map = {}
for _, row in df.dropna(subset=['Item', 'Price', 'Category']).iterrows():
    key = (row['Category'], row['Item'])
    if key not in item_price_map:
        item_price_map[key] = row['Price']

def fill_price(row):
    if pd.isna(row['Price']) and not pd.isna(row['Category']) and not pd.isna(row['Item']):
        key = (row['Category'], row['Item'])
        return item_price_map.get(key, row['Price'])
    return row['Price']

df['Price'] = df.apply(fill_price, axis=1)
price_filled = df['Price'].notna().sum() - (17534 - 876)
print(f'填充Price数量: {price_filled}')

# 5. 填充Quantity和Order Total（相互推导）
# 先根据Order Total和Price计算Quantity
mask = df['Quantity'].isna() & df['Price'].notna() & df['Order Total'].notna()
df.loc[mask, 'Quantity'] = df.loc[mask, 'Order Total'] / df.loc[mask, 'Price']

# 再根据Price和Quantity计算Order Total
mask = df['Order Total'].isna() & df['Price'].notna() & df['Quantity'].notna()
df.loc[mask, 'Order Total'] = df.loc[mask, 'Price'] * df.loc[mask, 'Quantity']

print(f'填充后Quantity缺失: {df["Quantity"].isna().sum()}')
print(f'填充后Order Total缺失: {df["Order Total"].isna().sum()}')

# 6. 填充Payment Method（使用众数）
payment_mode = df['Payment Method'].mode()[0]
df['Payment Method'] = df['Payment Method'].fillna(payment_mode)
print(f'Payment Method填充为: {payment_mode}')

# 7. 删除无法修复的行（仍有缺失值的行）
rows_before = len(df)
df_clean = df.dropna()
rows_removed = rows_before - len(df_clean)
print(f'删除无法修复的行: {rows_removed} 行')

# 8. 数据类型转换
df_clean['Quantity'] = df_clean['Quantity'].astype(int)
df_clean['Order Total'] = df_clean['Order Total'].astype(float)
df_clean['Price'] = df_clean['Price'].astype(float)

# 9. 添加时间维度特征
df_clean['Year'] = df_clean['Order Date'].dt.year
df_clean['Month'] = df_clean['Order Date'].dt.month
df_clean['Quarter'] = df_clean['Order Date'].dt.quarter
df_clean['DayOfWeek'] = df_clean['Order Date'].dt.day_name()
df_clean['MonthName'] = df_clean['Order Date'].dt.month_name()

print()
print('=== 清洗后数据质量 ===')
print(f'最终数据: {len(df_clean)} 行 × {len(df_clean.columns)} 列')
print()
print('缺失值统计:')
print(df_clean.isnull().sum())
print()
print('数据类型:')
print(df_clean.dtypes)
print()

# 保存清洗后的数据
df_clean.to_csv(r'C:\Users\james\Desktop\IOM209\restaurant_sales_data_cleaned.csv', index=False)
print('清洗后的数据已保存至: restaurant_sales_data_cleaned.csv')
