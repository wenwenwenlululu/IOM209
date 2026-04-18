import pandas as pd
import numpy as np

# 加载清洗后的数据
df = pd.read_csv(r'C:\Users\james\Desktop\IOM209\restaurant_sales_data_cleaned.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])

print('=' * 60)
print('餐厅销售数据分析报告')
print('=' * 60)
print()

# 1. 总体销售指标
print('【一、总体销售指标】')
total_revenue = df['Order Total'].sum()
total_orders = len(df)
avg_order_value = df['Order Total'].mean()
total_customers = df['Customer ID'].nunique()
avg_items_per_order = df['Quantity'].mean()

print(f'总营收: ${total_revenue:,.2f}')
print(f'总订单数: {total_orders:,}')
print(f'平均订单金额: ${avg_order_value:.2f}')
print(f'独立客户数: {total_customers:,}')
print(f'平均每单商品数: {avg_items_per_order:.1f}')
print()

# 2. 品类表现分析
print('【二、品类表现分析】')
category_stats = df.groupby('Category').agg({
    'Order Total': ['sum', 'mean', 'count'],
    'Quantity': 'sum'
}).round(2)
category_stats.columns = ['总营收', '平均订单金额', '订单数', '销售数量']
category_stats['营收占比%'] = (category_stats['总营收'] / total_revenue * 100).round(2)
category_stats = category_stats.sort_values('总营收', ascending=False)
print(category_stats)
print()

# 3. 商品表现分析（Top 10）
print('【三、Top 10 热销商品】')
item_stats = df.groupby(['Category', 'Item']).agg({
    'Order Total': 'sum',
    'Quantity': 'sum',
    'Order ID': 'count'
}).round(2)
item_stats.columns = ['总营收', '销售数量', '订单数']
item_stats['平均单价'] = (item_stats['总营收'] / item_stats['销售数量']).round(2)
top_items = item_stats.sort_values('总营收', ascending=False).head(10)
print(top_items)
print()

# 4. 时间趋势分析
print('【四、时间趋势分析】')

# 按年份
yearly = df.groupby('Year').agg({
    'Order Total': 'sum',
    'Order ID': 'count'
}).round(2)
yearly.columns = ['年度营收', '订单数']
yearly['同比增长%'] = yearly['年度营收'].pct_change() * 100
print('年度趋势:')
print(yearly)
print()

# 按月份（跨年度汇总）
monthly = df.groupby('MonthName').agg({
    'Order Total': 'sum',
    'Order ID': 'count'
}).round(2)
monthly.columns = ['月度营收', '订单数']
month_order = ['January', 'February', 'March', 'April', 'May', 'June',
               'July', 'August', 'September', 'October', 'November', 'December']
monthly = monthly.reindex(month_order)
print('月度趋势（跨年度汇总）:')
print(monthly)
print()

# 按季度
quarterly = df.groupby(['Year', 'Quarter']).agg({
    'Order Total': 'sum',
    'Order ID': 'count'
}).round(2)
quarterly.columns = ['季度营收', '订单数']
print('季度趋势:')
print(quarterly)
print()

# 按星期几
dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
dow_stats = df.groupby('DayOfWeek').agg({
    'Order Total': ['sum', 'mean'],
    'Order ID': 'count'
}).round(2)
dow_stats.columns = ['总营收', '平均订单金额', '订单数']
dow_stats = dow_stats.reindex(dow_order)
print('星期几趋势:')
print(dow_stats)
print()

# 5. 支付方式分析
print('【五、支付方式分析】')
payment_stats = df.groupby('Payment Method').agg({
    'Order Total': ['sum', 'mean', 'count']
}).round(2)
payment_stats.columns = ['总营收', '平均订单金额', '订单数']
payment_stats['营收占比%'] = (payment_stats['总营收'] / total_revenue * 100).round(2)
payment_stats = payment_stats.sort_values('总营收', ascending=False)
print(payment_stats)
print()

# 6. 客户分析
print('【六、客户分析】')
customer_stats = df.groupby('Customer ID').agg({
    'Order Total': ['sum', 'mean', 'count']
}).round(2)
customer_stats.columns = ['总消费', '平均消费', '订单数']

print(f'客户消费分布:')
print(f'  平均客户价值: ${customer_stats["总消费"].mean():.2f}')
print(f'  客户价值中位数: ${customer_stats["总消费"].median():.2f}')
print(f'  最高消费客户: ${customer_stats["总消费"].max():.2f}')
print(f'  客户平均订单数: {customer_stats["订单数"].mean():.1f}')
print()

# RFM简单分析
print('Top 10 高价值客户:')
top_customers = customer_stats.sort_values('总消费', ascending=False).head(10)
print(top_customers)
print()

# 7. 价格分析
print('【七、价格带分析】')
df['Price_Band'] = pd.cut(df['Price'], bins=[0, 3, 6, 10, 15, 25], 
                          labels=['低价($0-3)', '中低价($3-6)', '中价($6-10)', '中高价($10-15)', '高价($15+)'])
price_band = df.groupby('Price_Band').agg({
    'Order Total': 'sum',
    'Order ID': 'count',
    'Quantity': 'sum'
}).round(2)
price_band.columns = ['总营收', '订单数', '销售数量']
price_band['营收占比%'] = (price_band['总营收'] / total_revenue * 100).round(2)
print(price_band)
print()

print('=' * 60)
print('数据分析完成')
print('=' * 60)
