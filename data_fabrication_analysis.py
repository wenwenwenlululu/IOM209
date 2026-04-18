import pandas as pd
import numpy as np

df = pd.read_csv(r'C:\Users\james\Desktop\IOM209\restaurant_sales_data.csv')

print('=' * 70)
print('数据编纂/质量问题详细分析')
print('=' * 70)
print()

# 1. 缺失值详细分析
print('【一、缺失值分布】')
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(2)
missing_df = pd.DataFrame({
    '缺失数量': missing, 
    '缺失比例%': missing_pct,
    '数据类型': df.dtypes
})
missing_df = missing_df[missing_df['缺失数量'] > 0].sort_values('缺失比例%', ascending=False)
print(missing_df)
print()

# 2. 缺失模式分析
print('【二、缺失模式分析】')
print('同时缺失的字段组合:')
print()

# Item缺失时，其他字段的情况
item_missing = df[df['Item'].isnull()]
print(f'1. Item缺失记录: {len(item_missing)} 条')
print(f'   - 同时Price缺失: {item_missing["Price"].isnull().sum()} 条')
print(f'   - 同时Quantity缺失: {item_missing["Quantity"].isnull().sum()} 条')
print(f'   - 同时Order Total缺失: {item_missing["Order Total"].isnull().sum()} 条')
print()

# Price缺失时的情况
price_missing = df[df['Price'].isnull()]
print(f'2. Price缺失记录: {len(price_missing)} 条')
print(f'   - 同时Item缺失: {price_missing["Item"].isnull().sum()} 条')
print(f'   - 同时Quantity缺失: {price_missing["Quantity"].isnull().sum()} 条')
print()

# Quantity和Order Total同时缺失
qty_total_missing = df[(df['Quantity'].isnull()) & (df['Order Total'].isnull())]
print(f'3. Quantity和Order Total同时缺失: {len(qty_total_missing)} 条')
print()

# 3. 可推导的缺失值
print('【三、可推导的缺失值】')
print('通过业务逻辑可以填充的缺失值:')
print()

# 可以通过Price × Quantity计算Order Total的情况
calc_possible = df[(df['Order Total'].isnull()) & (df['Price'].notna()) & (df['Quantity'].notna())]
print(f'1. Order Total缺失但Price和Quantity存在: {len(calc_possible)} 条 (可推导)')

# 可以通过Order Total / Price计算Quantity的情况
qty_calc_possible = df[(df['Quantity'].isnull()) & (df['Order Total'].notna()) & (df['Price'].notna())]
print(f'2. Quantity缺失但Order Total和Price存在: {len(qty_calc_possible)} 条 (可推导)')

# 可以通过Order Total / Quantity计算Price的情况
price_calc_possible = df[(df['Price'].isnull()) & (df['Order Total'].notna()) & (df['Quantity'].notna())]
print(f'3. Price缺失但Order Total和Quantity存在: {len(price_calc_possible)} 条 (可推导)')
print()

# 4. 无法修复的记录
print('【四、无法修复的记录】')
unfixable = df[(df['Price'].isnull()) & (df['Quantity'].isnull()) & (df['Order Total'].isnull())]
print(f'Price、Quantity、Order Total全部缺失: {len(unfixable)} 条')
print()

# 5. 数据一致性检查
print('【五、数据一致性检查】')
df_complete = df.dropna(subset=['Price', 'Quantity', 'Order Total'])
df_complete['Calculated'] = df_complete['Price'] * df_complete['Quantity']
inconsistent = df_complete[abs(df_complete['Order Total'] - df_complete['Calculated']) > 0.01]
print(f'Price × Quantity ≠ Order Total 的记录: {len(inconsistent)} 条')
if len(inconsistent) > 0:
    print('示例:')
    print(inconsistent[['Order ID', 'Price', 'Quantity', 'Order Total', 'Calculated']].head())
print()

# 6. 异常值检查
print('【六、异常值检查】')
print(f'Price范围: {df["Price"].min()} - {df["Price"].max()}')
print(f'Quantity范围: {df["Quantity"].min()} - {df["Quantity"].max()}')
print(f'Order Total范围: {df["Order Total"].min()} - {df["Order Total"].max()}')
print()

# 检查Quantity是否为整数
df_qty_valid = df.dropna(subset=['Quantity'])
non_int_qty = df_qty_valid[~df_qty_valid['Quantity'].apply(lambda x: float(x).is_integer())]
print(f'Quantity非整数的记录: {len(non_int_qty)} 条')
print()

# 7. 日期问题
print('【七、日期问题】')
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
invalid_dates = df['Order Date'].isnull().sum()
print(f'无效日期: {invalid_dates} 条')
print(f'日期范围: {df["Order Date"].min()} 至 {df["Order Date"].max()}')
print()

# 8. 重复检查
print('【八、重复记录检查】')
duplicates = df[df.duplicated(subset=['Order ID'], keep=False)]
print(f'重复Order ID: {len(duplicates)} 条')
print()

# 9. 类别与商品不匹配
print('【九、类别与商品一致性】')
df_item_valid = df.dropna(subset=['Item', 'Category'])
cat_item_groups = df_item_valid.groupby('Category')['Item'].unique()
print('每个类别的商品种类数:')
for cat, items in cat_item_groups.items():
    print(f'  {cat}: {len(items)} 种商品')
print()

# 10. 支付方式问题
print('【十、支付方式问题】')
payment_missing = df['Payment Method'].isnull().sum()
print(f'缺失支付方式: {payment_missing} 条 ({payment_missing/len(df)*100:.2f}%)')
print('支付方式分布:')
print(df['Payment Method'].value_counts(dropna=False))
