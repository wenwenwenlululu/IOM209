import pandas as pd
import numpy as np

df = pd.read_csv(r'C:\Users\james\Desktop\IOM209\restaurant_sales_data.csv')

print('=== 类别分布 ===')
print(df['Category'].value_counts())
print()

print('=== 支付方式分布 ===')
print(df['Payment Method'].value_counts(dropna=False))
print()

print('=== 商品名称样本（前20个唯一值） ===')
print(df['Item'].value_counts().head(20))
print()

print('=== 订单总额与价格×数量的一致性检查 ===')
df_check = df.dropna(subset=['Price', 'Quantity', 'Order Total'])
df_check['Calculated_Total'] = df_check['Price'] * df_check['Quantity']
inconsistent = df_check[abs(df_check['Order Total'] - df_check['Calculated_Total']) > 0.01]
print(f'不一致订单数: {len(inconsistent)} / {len(df_check)} ({len(inconsistent)/len(df_check)*100:.2f}%)')
if len(inconsistent) > 0:
    print(inconsistent[['Order ID', 'Price', 'Quantity', 'Order Total', 'Calculated_Total']].head())
print()

print('=== 日期范围 ===')
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
print(f'日期范围: {df["Order Date"].min()} 至 {df["Order Date"].max()}')
print(f'无效日期数: {df["Order Date"].isnull().sum()}')
print()

print('=== 价格异常值检查 ===')
print(f'价格范围: {df["Price"].min()} - {df["Price"].max()}')
print(f'数量为0或负数的记录: {len(df[df["Quantity"] <= 0])}')
