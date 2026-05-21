import os
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import rcParams

def analyze_sales_data(file, output_dir="output"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
    rcParams['axes.unicode_minus'] = False
    
    df = pd.read_excel(file)
    
    required_fields = ['日期', '商品名称', '商品类别', '地区', '销量', '销售额', '客单价']
    missing_fields = [field for field in required_fields if field not in df.columns]
    if missing_fields:
        raise ValueError("Excel缺少必要字段，请按模板修改后重新上传。")
    
    if df.empty:
        raise ValueError("Excel数据为空")
    
    try:
        df['日期'] = pd.to_datetime(df['日期'])
    except Exception as e:
        raise ValueError(f"日期格式转换失败：{str(e)}")
    
    try:
        total_sales = float(df['销售额'].sum())
        total_quantity = int(df['销量'].sum())
        avg_unit_price = float(df['客单价'].mean())
    except Exception as e:
        raise ValueError(f"数值计算失败：{str(e)}")
    
    product_sales = df.groupby('商品名称')['销售额'].sum().sort_values(ascending=False)
    category_sales = df.groupby('商品类别')['销售额'].sum().sort_values(ascending=False)
    region_sales = df.groupby('地区')['销售额'].sum().sort_values(ascending=False)
    daily_sales = df.groupby('日期')['销售额'].sum().sort_index()
    
    top_product = product_sales.index[0]
    top_category = category_sales.index[0]
    lowest_region = region_sales.index[-1]
    top5_products = product_sales.head(5)
    
    chart_paths = []
    
    plt.figure(figsize=(10, 6))
    top5_products.plot(kind='bar')
    plt.title('商品销售额TOP5')
    plt.xlabel('商品名称')
    plt.ylabel('销售额')
    plt.xticks(rotation=45)
    plt.tight_layout()
    top5_path = os.path.join(output_dir, '商品销售额TOP5.png')
    plt.savefig(top5_path)
    plt.close()
    chart_paths.append(top5_path)
    
    plt.figure(figsize=(12, 7))
    region_sales.plot(kind='bar', color='#6f9690')
    plt.title('地区销售额对比', fontsize=14, fontweight='bold')
    plt.xlabel('地区', fontsize=12)
    plt.ylabel('销售额', fontsize=12)
    plt.xticks(rotation=45, ha='right', fontsize=10)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout(pad=3.0)
    region_path = os.path.join(output_dir, '地区销售额对比.png')
    plt.savefig(region_path, dpi=150, bbox_inches='tight')
    plt.close()
    chart_paths.append(region_path)
    
    plt.figure(figsize=(12, 6))
    daily_sales.plot(kind='line', marker='o')
    plt.title('每日销售额趋势')
    plt.xlabel('日期')
    plt.ylabel('销售额')
    plt.tight_layout()
    daily_path = os.path.join(output_dir, '每日销售额趋势.png')
    plt.savefig(daily_path)
    plt.close()
    chart_paths.append(daily_path)
    
    tips = [
        f"{top_product} 是当前销售额最高商品，可作为重点分析对象。",
        f"{lowest_region} 地区销售表现相对较低，建议分析该地区推广、需求或渠道问题。",
        f"{top_category} 品类整体表现较好，可以结合商品组合设计促销活动。"
    ]
    
    analysis_result = {
        "总销售额": round(total_sales, 2),
        "总销量": total_quantity,
        "平均客单价": round(avg_unit_price, 2),
        "销售额最高商品": top_product,
        "销售额最高品类": top_category,
        "销售表现最低地区": lowest_region,
        "商品销售额TOP5": top5_products.to_dict(),
        "地区销售额": region_sales.to_dict(),
        "商品类别销售额": category_sales.to_dict(),
        "初步提示": tips
    }
    
    return analysis_result, chart_paths
