# Data Analytics with Python - Automotive Case Study

## English

This repository contains Group 06's Python-based data analytics case study for an automotive supply-chain and vehicle-registration dataset. The work combines exploratory analysis, statistical modeling, data integration across normalized files, and a small Streamlit dashboard for summarizing repair-part consumption and forecasting 2017 demand.

### Repository Contents

| Path | Description |
| --- | --- |
| `General_Tasks_Group_06.ipynb` | Main analysis notebook covering the case-study tasks. |
| `case_study_app_group_06.py` | Streamlit dashboard for historical part-consumption summaries and 2017 forecasts. |
| `final_data_group_06.csv` | Prepared dataset used by the dashboard. |
| `outputs/recommendations_2017.csv` | Exported 2017 recommendation output. |
| `data/` | Raw and intermediate datasets for vehicles, components, individual parts, logistics delays, registrations, and geodata. |

### Analysis Scope

The notebook documents the following tasks:

1. Logistics-delay analysis for component K7, including delay distribution, weekend adjustment, density visualization, and defect-rate interpretation.
2. Discussion of normalized data storage across separate domain-specific files.
3. Analysis of vehicles containing selected individual parts.
4. Attribute and data-type review of the vehicle-registration table.
5. Linear modeling of mileage at failure for OEM1 vehicles and recommendations based on model coefficients.
6. Traceability investigation for a hit-and-run case using component, vehicle, and registration data.

The Streamlit app focuses on repair-part consumption. It reads `final_data_group_06.csv`, expands comma-separated broken-component values, summarizes historical counts for 2014-2016, and forecasts 2017 quantities by city and component using either a three-year average or a simple linear trend.

### Setup

Create and activate a Python environment, then install the required packages:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas numpy streamlit plotly matplotlib scipy statsmodels jupyter openpyxl
```

### Run the Notebook

```bash
jupyter notebook General_Tasks_Group_06.ipynb
```

### Run the Dashboard

```bash
streamlit run case_study_app_group_06.py
```

The dashboard defaults to `final_data_group_06.csv`. If the file is moved, update the CSV path in the sidebar.

### Data Notes

The raw datasets in `data/` are large and include CSV, TXT, and XLSX files. When storing the complete project on GitHub, large data files should be managed with Git LFS to avoid GitHub's normal file-size limit.

### Main Outputs

- Historical repair-part consumption by city, component, and year.
- 2017 forecast detail by city and component.
- 2017 total recommended quantities by city.
- `outputs/recommendations_2017.csv` as an exported recommendation file.

## 中文

本仓库包含第 06 组基于 Python 的汽车行业数据分析案例研究。项目围绕汽车供应链、零部件、车辆登记和故障数据展开，包含探索性分析、统计建模、跨规范化数据文件的数据整合，以及一个用于汇总维修零部件消耗并预测 2017 年需求的 Streamlit 仪表盘。

### 仓库内容

| 路径 | 说明 |
| --- | --- |
| `General_Tasks_Group_06.ipynb` | 主要分析 notebook，覆盖案例研究任务。 |
| `case_study_app_group_06.py` | Streamlit 仪表盘，用于历史零部件消耗汇总和 2017 年预测。 |
| `final_data_group_06.csv` | 仪表盘使用的整理后数据集。 |
| `outputs/recommendations_2017.csv` | 导出的 2017 年推荐结果。 |
| `data/` | 原始和中间数据，包括车辆、组件、单个零件、物流延迟、登记信息和地理数据。 |

### 分析范围

notebook 记录了以下任务：

1. 对组件 K7 进行物流延迟分析，包括延迟分布、周末调整、密度可视化和缺陷率解释。
2. 讨论将数据拆分为多个领域文件进行规范化存储的优点。
3. 分析包含指定单个零件的车辆。
4. 检查车辆登记表中的字段和数据类型。
5. 为 OEM1 车辆建立故障里程线性模型，并根据模型系数提出建议。
6. 通过组件、车辆和登记数据进行肇事逃逸案例追踪。

Streamlit 仪表盘聚焦维修零部件消耗。它读取 `final_data_group_06.csv`，展开以逗号分隔的故障组件，汇总 2014-2016 年的历史数量，并使用三年平均值或简单线性趋势按城市和组件预测 2017 年需求。

### 环境配置

创建并激活 Python 环境，然后安装依赖：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas numpy streamlit plotly matplotlib scipy statsmodels jupyter openpyxl
```

### 运行 Notebook

```bash
jupyter notebook General_Tasks_Group_06.ipynb
```

### 运行仪表盘

```bash
streamlit run case_study_app_group_06.py
```

仪表盘默认读取 `final_data_group_06.csv`。如果文件位置发生变化，可以在侧边栏中修改 CSV 路径。

### 数据说明

`data/` 中的原始数据较大，包含 CSV、TXT 和 XLSX 文件。若要将完整项目保存到 GitHub，建议使用 Git LFS 管理大文件，以避免 GitHub 普通 Git 文件大小限制。

### 主要输出

- 按城市、组件和年份汇总的历史维修零部件消耗。
- 按城市和组件生成的 2017 年预测明细。
- 按城市汇总的 2017 年推荐数量。
- 导出的推荐文件 `outputs/recommendations_2017.csv`。
