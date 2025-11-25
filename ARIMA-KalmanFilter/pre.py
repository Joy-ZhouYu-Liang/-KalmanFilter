import akshare as ak
import pandas as pd

def get_hsz300_minute_data(date_str):
    """
    获取指定日期的沪深300指数每分钟收盘价
    
    Parameters:
    date_str: str, 格式为 'YYYY-MM-DD'，例如 '2023-10-27'
    
    Returns:
    pandas.DataFrame, 包含分钟级数据的DataFrame
    """
    # 获取沪深300指数分钟数据
    # 注意：这里使用上证指数的分钟数据作为示例，沪深300指数的代码是000300
    stock_zh_a_minute = ak.stock_zh_a_minute(
        symbol="sz399300",  # 沪深300指数代码
        period="1",       # 1分钟线
        adjust=""         # 不复权
    )
    
    # 筛选指定日期的数据
    stock_zh_a_minute['day'] = pd.to_datetime(stock_zh_a_minute['day'])
    date_data = stock_zh_a_minute[stock_zh_a_minute['day'].dt.date == pd.to_datetime(date_str).date()]
    
    # 只保留收盘价和时间
    result = date_data[['day', 'close']].copy()
    result.columns = ['day', 'close_price']
    
    return result

# 示例：获取2023年10月27日的沪深300指数每分钟收盘价
try:
    date = "2025-11-20"  # 可以修改为需要查询的日期
    minute_data = get_hsz300_minute_data(date)
    
    print(f"沪深300指数 {date} 每分钟收盘价数据:")
    print(minute_data.head(10))  # 显示前10条记录
    print(f"\n总共有 {len(minute_data)} 条记录")
    minute_data.to_csv(f"hsz300_minute_{date}.csv", index=False)
    
    # 如果需要，可以保存到CSV文件
    # minute_data.to_csv(f"hsz300_minute_{date}.csv", index=False)
    
except Exception as e:
    print(f"获取数据时出现错误: {e}")
    print("请注意:")
    print("1. 确保akshare库已安装: pip install akshare")
    print("2. 只能查询交易日的数据")
    print("3. 数据可能因市场休市而为空")



