import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="民航航班运行分析看板", layout="wide")
st.title("✈️ 民航航班运行交互式分析看板")

@st.cache_data
def load_data():
    df = pd.read_csv(
        "flights_data.csv",
        low_memory=False
    )
    # 保留我们需要的列，减少内存占用
    df = df[["MONTH", "DAY", "DEPARTURE_TIME", "ORIGIN_AIRPORT", "ARRIVAL_DELAY"]].copy()
    # 删除到达延误为空的行
    df = df.dropna(subset=["ARRIVAL_DELAY"])

    # 采样：如果行数大于 10 万，随机取 10 万行，避免卡顿
    if len(df) > 100000:
        df = df.sample(100000, random_state=42)

    # 行业标准：延误 >15 分钟判定为延误
    df["is_delay"] = df["ARRIVAL_DELAY"] > 15

    # 起飞时段划分
    df["DEPARTURE_TIME"] = pd.to_numeric(df["DEPARTURE_TIME"], errors="coerce")
    df = df.dropna(subset=["DEPARTURE_TIME"])
    df["period"] = pd.cut(
        df["DEPARTURE_TIME"],
        bins=[0, 600, 1200, 1800, 2400],
        labels=["凌晨", "上午", "下午", "晚间"]
    )
    return df

df = load_data()

# 侧边筛选
st.sidebar.header("筛选条件")
airport_list = sorted(df["ORIGIN_AIRPORT"].unique())
select_airport = st.sidebar.multiselect("选择出发机场", airport_list, default=airport_list[:3])
month_list = sorted(df["MONTH"].unique())
select_month = st.sidebar.multiselect("选择月份", month_list, default=month_list)

filter_df = df[(df["ORIGIN_AIRPORT"].isin(select_airport)) & (df["MONTH"].isin(select_month))]

# 指标卡片
total_flight = len(filter_df)
if total_flight > 0:
    delay_count = filter_df["is_delay"].sum()
    on_time_rate = 1 - delay_count / total_flight
    avg_delay = filter_df[filter_df["is_delay"]]["ARRIVAL_DELAY"].mean()
else:
    delay_count = 0
    on_time_rate = 0
    avg_delay = 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("航班总数", total_flight)
col2.metric("延误航班数", delay_count)
col3.metric("准点率", f"{on_time_rate:.2%}")
col4.metric("平均延误时长(分)", f"{avg_delay:.1f}")

# 图表
st.subheader("图表分析")
c1, c2 = st.columns(2)

with c1:
    period_delay = filter_df.groupby("period")["is_delay"].sum().reset_index()
    fig1 = px.bar(period_delay, x="period", y="is_delay", title="各时段延误航班数量")
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    airport_stat = filter_df.groupby("ORIGIN_AIRPORT")["is_delay"].agg(["count", "sum"]).reset_index()
    airport_stat["on_time_rate"] = 1 - airport_stat["sum"] / airport_stat["count"]
    fig2 = px.bar(airport_stat, x="ORIGIN_AIRPORT", y="on_time_rate", title="机场准点率对比")
    st.plotly_chart(fig2, use_container_width=True)

fig3 = px.histogram(filter_df, x="ARRIVAL_DELAY", title="延误时长分布", range_x=[0, 200])
st.plotly_chart(fig3, use_container_width=True)

st.subheader("📌 分析结论参考")
st.markdown("""
1. 观察一天中不同时段延误数量，识别高峰压力；
2. 对比各机场准点率，识别运行压力较高的机场；
3. 旅客可参考结果错峰出行，航司可针对性调配保障资源。
""")

st.download_button("导出当前筛选数据", data=filter_df.to_csv(index=False), file_name="filter_flight.csv")
