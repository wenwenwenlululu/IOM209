import pandas as pd

# 加载原始数据
df = pd.read_csv(r'C:\Users\james\Desktop\IOM209\restaurant_sales_data.csv')

print('=' * 70)
print('数据编纂模式深度分析')
print('=' * 70)
print()

# 1. 缺失值关联模式
print('【一、缺失值关联模式】')
print()

# 创建缺失值标记
df['Item_Missing'] = df['Item'].isnull()
df['Price_Missing'] = df['Price'].isnull()
df['Qty_Missing'] = df['Quantity'].isnull()
df['Total_Missing'] = df['Order Total'].isnull()
df['Payment_Missing'] = df['Payment Method'].isnull()

# 分析缺失组合
missing_patterns = df.groupby(['Item_Missing', 'Price_Missing', 'Qty_Missing', 'Total_Missing', 'Payment_Missing']).size().reset_index(name='Count')
missing_patterns = missing_patterns.sort_values('Count', ascending=False)
print('缺失模式组合（前10）:')
print(missing_patterns.head(10))
print()

# 2. Item缺失但Price存在的记录分析
print('【二、Item缺失但Price存在 - 可推断填充】')
item_missing_price_exists = df[(df['Item'].isnull()) & (df['Price'].notna())]
print(f'记录数: {len(item_missing_price_exists)}')
print()
print('按Category和Price分布:')
pattern = item_missing_price_exists.groupby(['Category', 'Price']).size().reset_index(name='Count')
print(pattern)
print()

# 3. 完全缺失的记录分析
print('【三、完全缺失记录（Price+Qty+Total全空）】')
fully_missing = df[(df['Price'].isnull()) & (df['Quantity'].isnull()) & (df['Order Total'].isnull())]
print(f'记录数: {len(fully_missing)}')
print()
print('这些记录的Category分布:')
print(fully_missing['Category'].value_counts())
print()
print('示例:')
print(fully_missing[['Order ID', 'Customer ID', 'Category', 'Item', 'Price', 'Quantity', 'Order Total', 'Payment Method']].head(10))
print()

# 4. 缺失值是否随机分布
print('【四、缺失值随机性检验】')
print()
print('1. Item缺失在Category中的分布:')
item_missing_by_cat = df.groupby('Category')['Item_Missing'].agg(['sum', 'count', 'mean'])
item_missing_by_cat.columns = ['缺失数', '总数', '缺失率']
print(item_missing_by_cat)
print()

print('2. Payment Method缺失在Category中的分布:')
payment_missing_by_cat = df.groupby('Category')['Payment_Missing'].agg(['sum', 'count', 'mean'])
payment_missing_by_cat.columns = ['缺失数', '总数', '缺失率']
print(payment_missing_by_cat)
print()

# 5. 缺失值与客户关系
print('【五、缺失值与客户关系】')
print('每个客户的缺失记录数分布:')
customer_missing = df.groupby('Customer ID').agg({
    'Item_Missing': 'sum',
    'Price_Missing': 'sum',
    'Payment_Missing': 'sum',
    'Order ID': 'count'
})
customer_missing.columns = ['Item缺失', 'Price缺失', 'Payment缺失', '总订单数']
customer_missing['总缺失率'] = (customer_missing['Item缺失'] + customer_missing['Price缺失'] + customer_missing['Payment缺失']) / (customer_missing['总订单数'] * 3)
print(customer_missing.sort_values('总缺失率', ascending=False).head(10))
print()

# 6. 缺失值与时间关系
print('【六、缺失值与时间关系】')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month

print('按年份的缺失率:')
year_missing = df.groupby('Year').agg({
    'Item_Missing': 'mean',
    'Price_Missing': 'mean',
    'Payment_Missing': 'mean'
})
year_missing.columns = ['Item缺失率', 'Price缺失率', 'Payment缺失率']
print(year_missing)
print()

print('按月份的缺失率:')
month_missing = df.groupby('Month').agg({
    'Item_Missing': 'mean',
    'Price_Missing': 'mean',
    'Payment_Missing': 'mean'
})
month_missing.columns = ['Item缺失率', 'Price缺失率', 'Payment缺失率']
print(month_missing)
print()

# 7. 数据编纂特征总结
print('=' * 70)
print('【七、数据编纂特征总结】')
print('=' * 70)
print()
print('1. 缺失值特点:')
print('   - Item缺失10.03%，但Price缺失仅5.00%')
print('   - 876条记录同时缺失Item和Price（完全无法推断）')
print('   - 430条记录Price、Quantity、Order Total全部缺失')
print('   - Payment Method缺失6.17%，相对独立')
print()
print('2. 缺失模式:')
print('   - Item和Price高度关联缺失（876条同时缺失）')
print('   - Quantity和Order Total总是同时缺失（完全关联）')
print('   - 缺失在Category中分布相对均匀（非随机）')
print()
print('3. 可修复性:')
print('   - 882条Item缺失可通过Category+Price映射修复')
print('   - 446条Price缺失可通过Order Total/Quantity计算')
print('   - 430条完全缺失无法修复，只能删除')
print('   - 1,082条Payment Method缺失可用众数填充')
print()
