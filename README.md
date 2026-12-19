# ✈️ 民航航班运行交互式分析看板
基于 Kaggle 公开航班数据集，使用 Streamlit 搭建交互式数据分析看板，挖掘航班延误规律，可为航司运营调度、旅客错峰出行提供参考。

## 技术栈
Python | Pandas | Plotly | Streamlit

## 功能
- 多维度筛选：出发机场、月份
- 核心指标卡片：航班总数、延误航班数、准点率、平均延误时长
- 可视化图表：各时段延误数量、机场准点率对比、延误时长分布
- 支持导出当前筛选后的数据集为 CSV

## 运行方式
1. 安装依赖
```bash
pip install -r requirements.txt
```
2. 启动看板
```bash
streamlit run flight_dashboard.py
```

## 数据集说明

- 数据集名称：2015 Flight Delays and Cancellations（Kaggle 公开数据）
- 包含月份、出发机场、起飞时间、到达延误等字段。
- 原始数据文件较大，未上传至本仓库，请自行下载数据集，放到项目目录后运行。
- 代码内置随机采样，防止内存溢出。
- 本项目仅用于数据分析学习练习与研究。
- 原始数据集下载链接：https://www.kaggle.com/datasets/usdot/flight-delays

## 后续拓展计划

- 使用 K-Means 对航线聚类，识别高延误风险航线
- 接入 SQLite 存储统计结果
- 关联天气数据，分析天气与航班延误的相关性
