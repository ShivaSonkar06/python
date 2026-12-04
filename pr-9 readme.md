<div align="center">

# 🚀 Sales Data Analysis & Visualization **v2**

### 📈 *Load it. Clean it. Crunch it. Plot it. Understand your sales in minutes.*

![Version](https://img.shields.io/badge/version-2.0-ff69b4?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![Seaborn](https://img.shields.io/badge/Seaborn-4C9BB5?style=for-the-badge)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

**🎛️ 16 menu options · 📊 9 chart types · 🆕 Quick Sales Insights · 📅 Smart date parsing**

</div>

---

## 📚 Table of Contents

| | Section |
|---|---------|
| ✨ | [About](#-about) |
| 🆕 | [What's New in v2](#-whats-new-in-v2) |
| 🧰 | [Features](#-features) |
| 🔄 | [Workflow](#-workflow) |
| ⚙️ | [Installation](#️-installation) |
| ▶️ | [How to Run](#️-how-to-run) |
| 🎮 | [Menu Preview](#-menu-preview) |
| 🎨 | [Chart Gallery](#-chart-gallery) |
| 🧪 | [Expected Dataset](#-expected-dataset) |
| 💡 | [Tips](#-tips) |
| 👤 | [Author](#-author) |

---

## ✨ About

A **menu-driven Jupyter Notebook** that turns a plain sales CSV into a full analysis toolkit. There is no need to rewrite code for every task: just type a number, answer a few prompts, and get tables, statistics and charts instantly.

All the logic lives in one clean class, 🏗️ **`SalesDataAnalyzer`**, so the code stays organised and easy to extend.

---

## 🆕 What's New in v2

| | Upgrade | Details |
|---|---------|---------|
| 💰 | **Quick Sales Insights** (option 15) | One-click summary of total sales, total profit, profit margin, best and worst product/region and yearly growth % |
| 📅 | **Smart Date Parsing** | The `Date` column is auto-converted to real dates, and the tool tries both day-first and month-first formats to pick the one that parses best |
| 🛡️ | **Safer Input Handling** | Invalid columns, bad numbers, divide-by-zero, missing and empty files all show friendly messages instead of crashing |
| 📂 | **Re-load Anytime** | Option 1 lets you load a different CSV path without restarting |
| 🧼 | **Better Cleaning Report** | Shows missing values and duplicates **before** and **after** cleaning |

---

## 🧰 Features

### 📥 Data Preparation
- 📂 **Load Dataset** shows rows, columns, column names and a preview
- 🔍 **Explore Data** gives head, tail, column names, dtypes, `info()` and shape
- 🧹 **Clean Data** fills missing numbers with the *mean* and missing text with the *mode*, then drops duplicates
- 🔗 **Combine CSVs** concatenates rows or merges on a shared column (outer join)
- ✂️ **Split Data** breaks the data by any column and saves each group as `split_<value>.csv`

### 🧮 Analysis
- ➕ **Mathematical Operations**: add, subtract, multiply, divide or square a numeric column
- 🔎 **Search, Sort & Filter**: text search, numeric threshold, sorting and exact-value filter
- 📐 **Aggregation**: sum, mean, median, min, max, count and std, with optional group-by
- 📊 **Statistical Analysis**: descriptive stats, variance, standard deviation and quartiles
- 🧾 **Pivot Tables**: choose rows, values and optional columns
- 🔢 **NumPy Operations**: indexing, slicing, arithmetic, mean, std, variance and percentiles
- 💰 **Quick Sales Insights** 🆕: the business summary at a glance

### 🎨 Output
- 📉 **Data Visualization** offers 9 chart types
- 💾 **Save Visualization** exports PNG, JPG or PDF at 300 dpi
- 📤 **Export** saves the dataset or its statistics to CSV

---

## 🔄 Workflow

```mermaid
flowchart LR
    A[📂 Load CSV] --> B[🔍 Explore]
    B --> C[🧹 Clean]
    C --> D[🧮 Analyse]
    D --> E[💰 Insights]
    E --> F[🎨 Visualize]
    F --> G[💾 Save / 📤 Export]
```

---

## ⚙️ Installation

```bash
pip install pandas numpy matplotlib seaborn notebook
```

> 🐍 Requires **Python 3.8 or newer**. Works in Jupyter Notebook, JupyterLab and Google Colab.

---

## ▶️ How to Run

1. 📁 Place your CSV file where the notebook can find it. The default path is set in the first cell:
   ```python
   CSV_FILE = "Downloads/sample-simple.csv"
   ```
   Change it to your own file name or path.
2. 📓 Open **`pr-9_v2.ipynb`**.
3. ⏩ Click **Run All**.
4. 🎛️ The last cell starts the menu. Type a number and press **Enter**.

---

## 🎮 Menu Preview

```
================== Data Analysis & Visualization Program ==================
 1. Load Dataset                9. Statistical Analysis
 2. Explore Data               10. Create Pivot Table
 3. Clean Data                 11. NumPy Operations
 4. Mathematical Operations    12. Data Visualization
 5. Combine with Another CSV   13. Save Visualization
 6. Split Data                 14. Export Dataset or Report
 7. Search, Sort, Filter       15. Quick Sales Insights   🆕
 8. Aggregation Functions      16. Exit
======================================================================
```

---

## 🎨 Chart Gallery

| # | Chart | Use it for |
|---|-------|-----------|
| 1️⃣ | 📊 Bar plot | Comparing categories (e.g. sales by region) |
| 2️⃣ | 📈 Line plot | Trends over time |
| 3️⃣ | 🔵 Scatter plot | Relationship between two numbers |
| 4️⃣ | 🥧 Pie chart | Share of each category |
| 5️⃣ | 📶 Histogram | Distribution of values |
| 6️⃣ | 🌄 Stack plot | Parts adding up to a total |
| 7️⃣ | 📦 Box plot (Seaborn) | Spread and outliers |
| 8️⃣ | 🔥 Heatmap (Seaborn) | Correlation between columns |
| 9️⃣ | 🧱 Multiple subplots | Several views in one figure |

---

## 🧪 Expected Dataset

The tool works with any CSV, but **Quick Sales Insights** looks for these columns:

| Column | Used for |
|--------|----------|
| 💵 `Sales` | Total sales, rankings (required) |
| 💹 `Profit` | Profit and margin (required) |
| 🏷️ `Product` | Best and worst product (optional) |
| 🌍 `Region` | Best and worst region (optional) |
| 🗓️ `Year` | Yearly summary and growth % (optional) |
| 📅 `Date` | Auto-converted to a real date type (optional) |

## Screenshot 

<img width="870" height="768" alt="Screenshot 2026-12-04 183439" src="https://github.com/user-attachments/assets/dd135b56-df3a-4047-8139-ece473ed69aa" />
<img width="1163" height="783" alt="Screenshot 2026-12-04 183528" src="https://github.com/user-attachments/assets/7ebf1526-1171-4f14-988f-34a6657c28fc" />
<img width="1027" height="783" alt="Screenshot 2026-12-04 183507" src="https://github.com/user-attachments/assets/afd8a005-ddb4-4b84-a9b3-fad53b122282" />
<img width="1135" height="737" alt="Screenshot 2026-12-04 183333" src="https://github.com/user-attachments/assets/46ca6f38-62c1-4ee3-b6b9-1635807ecfc4" />
<img width="1040" height="735" alt="Screenshot 2026-12-04 183407" src="https://github.com/user-attachments/assets/9da0b35a-1f7b-4421-a723-b92a9df58119" />


---

## 💡 Tips

- 📌 Load a dataset first, because most options need data in memory.
- 🧼 Cleaning changes data **in memory only**, so use option **14** to save the result.
- 🖼️ Create a chart (option **12**) before saving it (option **13**).
- 🔤 Column names are **case-sensitive** when typed at a prompt.
- 🗂️ Files you create (`split_*.csv`, `cleaned_sales.csv`, chart images) are saved in the notebook's working folder.

---

## 👤 Author

**Your Name** · SONKAR SHIVA


