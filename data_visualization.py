import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 加载数据
df = pd.read_csv(r'C:\Users\james\Desktop\IOM209\restaurant_sales_data_cleaned.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])

# 设置样式
sns.set_style("whitegrid")
plt.figure(figsize=(20, 24))

# 1. 品类营收占比饼图
plt.subplot(4, 3, 1)
category_revenue = df.groupby('Category')['Order Total'].sum()
colors = plt.cm.Set3(np.linspace(0, 1, len(category_revenue)))
plt.pie(category_revenue, labels=category_revenue.index, autopct='%1.1f%%', colors=colors)
plt.title('品类营收占比', fontsize=14, fontweight='bold')

# 2. 品类订单数对比
plt.subplot(4, 3, 2)
category_orders = df.groupby('Category')['Order ID'].count().sort_values(ascending=True)
bars = plt.barh(category_orders.index, category_orders.values, color=plt.cm.Pastel1(np.linspace(0, 1, len(category_orders))))
plt.xlabel('订单数')
plt.title('各品类订单数', fontsize=14, fontweight='bold')
for i, v in enumerate(category_orders.values):
    plt.text(v + 20, i, str(v), va='center')

# 3. Top 10 商品营收
plt.subplot(4, 3, 3)
top_items = df.groupby('Item')['Order Total'].sum().sort_values(ascending=False).head(10)
plt.barh(range(len(top_items)), top_items.values, color=plt.cm.viridis(np.linspace(0, 1, len(top_items))))
plt.yticks(range(len(top_items)), top_items.index)
plt.xlabel('营收 ($)')
plt.title('Top 10 热销商品（营收）', fontsize=14, fontweight='bold')
plt.gca().invert_yaxis()

# 4. 月度营收趋势
plt.subplot(4, 3, 4)
monthly = df.groupby([df['Order Date'].dt.to_period('M')])['Order Total'].sum()
monthly.index = monthly.index.to_timestamp()
plt.plot(monthly.index, monthly.values, marker='o', linewidth=2, markersize=6, color='#2E86AB')
plt.fill_between(monthly.index, monthly.values, alpha=0.3, color='#2E86AB')
plt.xlabel('月份')
plt.ylabel('营收 ($)')
plt.title('月度营收趋势', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)

# 5. 星期几销售热度
plt.subplot(4, 3, 5)
dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
dow_revenue = df.groupby('DayOfWeek')['Order Total'].sum().reindex(dow_order)
colors = plt.cm.coolwarm(np.linspace(0.2, 0.8, len(dow_revenue)))
bars = plt.bar(dow_revenue.index, dow_revenue.values, color=colors)
plt.ylabel('营收 ($)')
plt.title('星期几营收分布', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)

# 6. 支付方式占比
plt.subplot(4, 3, 6)
payment_revenue = df.groupby('Payment Method')['Order Total'].sum()
plt.pie(payment_revenue, labels=payment_revenue.index, autopct='%1.1f%%', 
        colors=['#FF6B6B', '#4ECDC4', '#45B7D1'])
plt.title('支付方式营收占比', fontsize=14, fontweight='bold')

# 7. 年度对比
plt.subplot(4, 3, 7)
yearly = df.groupby('Year').agg({'Order Total': 'sum', 'Order ID': 'count'})
x = np.arange(len(yearly))
width = 0.35
bars1 = plt.bar(x - width/2, yearly['Order Total'], width, label='营收', color='#A8DADC')
ax2 = plt.gca().twinx()
bars2 = ax2.bar(x + width/2, yearly['Order ID'], width, label='订单数', color='#F4A261')
plt.xlabel('年份')
plt.gca().set_ylabel('营收 ($)', color='#A8DADC')
ax2.set_ylabel('订单数', color='#F4A261')
plt.title('年度营收与订单数对比', fontsize=14, fontweight='bold')
plt.xticks(x, yearly.index)

# 8. 价格带分布
plt.subplot(4, 3, 8)
df['Price_Band'] = pd.cut(df['Price'], bins=[0, 3, 6, 10, 15, 25], 
                          labels=['$0-3', '$3-6', '$6-10', '$10-15', '$15+'])
price_band = df.groupby('Price_Band')['Order Total'].sum()
plt.bar(price_band.index, price_band.values, color=plt.cm.Spectral(np.linspace(0, 1, len(price_band))))
plt.xlabel('价格带')
plt.ylabel('营收 ($)')
plt.title('价格带营收分布', fontsize=14, fontweight='bold')

# 9. 季度趋势
plt.subplot(4, 3, 9)
quarterly = df.groupby(['Year', 'Quarter'])['Order Total'].sum().reset_index()
quarterly['Year_Quarter'] = quarterly['Year'].astype(str) + '-Q' + quarterly['Quarter'].astype(str)
plt.plot(quarterly['Year_Quarter'], quarterly['Order Total'], marker='s', linewidth=2, markersize=8, color='#E63946')
plt.xlabel('季度')
plt.ylabel('营收 ($)')
plt.title('季度营收趋势', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)

# 10. 客户消费分布
plt.subplot(4, 3, 10)
customer_value = df.groupby('Customer ID')['Order Total'].sum()
plt.hist(customer_value, bins=20, color='#9B5DE5', edgecolor='white', alpha=0.7)
plt.xlabel('客户总消费 ($)')
plt.ylabel('客户数')
plt.title('客户消费分布', fontsize=14, fontweight='bold')
plt.axvline(customer_value.mean(), color='red', linestyle='--', label=f'均值: ${customer_value.mean():.0f}')
plt.legend()

# 11. 品类平均订单金额
plt.subplot(4, 3, 11)
category_avg = df.groupby('Category')['Order Total'].mean().sort_values(ascending=False)
bars = plt.bar(category_avg.index, category_avg.values, color=plt.cm.Set2(np.linspace(0, 1, len(category_avg))))
plt.ylabel('平均订单金额 ($)')
plt.title('各品类平均订单金额', fontsize=14, fontweight='bold')
plt.xticks(rotation=45)
for i, v in enumerate(category_avg.values):
    plt.text(i, v + 0.5, f'${v:.1f}', ha='center', va='bottom')

# 12. 商品销量Top 10
plt.subplot(4, 3, 12)
top_qty = df.groupby('Item')['Quantity'].sum().sort_values(ascending=False).head(10)
plt.barh(range(len(top_qty)), top_qty.values, color=plt.cm.plasma(np.linspace(0, 1, len(top_qty))))
plt.yticks(range(len(top_qty)), top_qty.index)
plt.xlabel('销售数量')
plt.title('Top 10 商品（销量）', fontsize=14, fontweight='bold')
plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig(r'C:\Users\james\Desktop\IOM209\restaurant_sales_dashboard.png', dpi=150, bbox_inches='tight')
print('可视化图表已保存至: restaurant_sales_dashboard.png')
plt.close()

# 创建第二个图表：热力图和详细分析
plt.figure(figsize=(16, 10))

# 1. 月度品类热力图
plt.subplot(2, 2, 1)
df['Month'] = df['Order Date'].dt.month
heatmap_data = df.pivot_table(values='Order Total', index='Category', columns='Month', aggfunc='sum')
sns.heatmap(heatmap_data, annot=True, fmt='.0f', cmap='YlOrRd', cbar_kws={'label': '营收 ($)'})
plt.title('月度品类营收热力图', fontsize=14, fontweight='bold')
plt.xlabel('月份')
plt.ylabel('品类')

# 2. 支付方式 x 品类
plt.subplot(2, 2, 2)
payment_cat = df.pivot_table(values='Order Total', index='Category', columns='Payment Method', aggfunc='sum')
sns.heatmap(payment_cat, annot=True, fmt='.0f', cmap='Blues', cbar_kws={'label': '营收 ($)'})
plt.title('支付方式 x 品类营收热力图', fontsize=14, fontweight='bold')
plt.xlabel('支付方式')
plt.ylabel('品类')

# 3. 星期几 x 品类
plt.subplot(2, 2, 3)
dow_cat = df.pivot_table(values='Order Total', index='Category', columns='DayOfWeek', aggfunc='sum')
dow_cat = dow_cat[['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']]
sns.heatmap(dow_cat, annot=True, fmt='.0f', cmap='Greens', cbar_kws={'label': '营收 ($)'})
plt.title('星期几 x 品类营收热力图', fontsize=14, fontweight='bold')
plt.xlabel('星期')
plt.ylabel('品类')

# 4. 年度月度趋势对比
plt.subplot(2, 2, 4)
for year in df['Year'].unique():
    year_data = df[df['Year'] == year].groupby('Month')['Order Total'].sum()
    plt.plot(year_data.index, year_data.values, marker='o', label=f'{year}年', linewidth=2)
plt.xlabel('月份')
plt.ylabel('营收 ($)')
plt.title('年度月度趋势对比', fontsize=14, fontweight='bold')
plt.legend()
plt.xticks(range(1, 13))

plt.tight_layout()
plt.savefig(r'C:\Users\james\Desktop\IOM209\restaurant_sales_heatmap.png', dpi=150, bbox_inches='tight')
print('热力图已保存至: restaurant_sales_heatmap.png')
plt.close()

print('所有可视化完成！')
