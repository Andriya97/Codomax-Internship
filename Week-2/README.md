# Sales Data Analysis Using Python

## Project Overview

This project focuses on analyzing a real-world electronics sales dataset using Python. The objective is to identify sales trends, evaluate product performance, and understand city-wise revenue distribution.

The project uses data cleaning, exploratory data analysis (EDA), and visualization techniques to extract meaningful business insights.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Visual Studio Code

## Dataset

The project uses a 2019 Electronics Sales Dataset containing approximately 186,850 records.

The dataset includes:
- Order ID
- Product
- Quantity Ordered
- Price Each
- Order Date
- Purchase Address

## Project Workflow

1. Imported the dataset using Pandas.
2. Inspected the dataset structure and data types.
3. Removed empty rows and repeated header rows.
4. Handled missing values.
5. Converted columns into appropriate data types.
6. Calculated total sales revenue.
7. Extracted month and city information.
8. Performed monthly sales analysis.
9. Identified top-selling products.
10. Analyzed city-wise sales performance.
11. Created visualizations using Matplotlib.
12. Generated final business insights.

## Key Analysis and Results

### 1. Overall Sales Performance

- Total Revenue: $34,492,035.97
- Total Orders: 178,437
- Total Unique Products: 19

### 2. Monthly Sales Analysis

- Highest Revenue Month: December
- Lowest Revenue Month: January

### 3. Product Performance

- Highest Revenue Product: MacBook Pro Laptop
- Most Purchased Product: AAA Batteries (4-pack)

### 4. City-wise Sales Analysis

- Highest Revenue City: San Francisco
- Lowest Revenue City: Austin

## Visualizations

The project includes three visualizations:

| Visualization | Description |
|---|---|
| monthly_sales.png | Monthly revenue comparison |
| top_products.png | Top 10 products by revenue |
| city_sales.png | Revenue distribution across cities |

All charts are available in the `visualizations` folder.

## Project Structure

```text
Week-2-Sales-Data-Analysis/
│
├── dataset/
│   └── Sales.csv
│
├── visualizations/
│   ├── monthly_sales.png
│   ├── top_products.png
│   └── city_sales.png
│
├── sales_analysis.py
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Andriya97/Codomax-Internship
```

### 2. Navigate to the project folder

```bash
cd Week-2-Sales-Data-Analysis
```

### 3. Install dependencies

```bash
pip install pandas numpy matplotlib
```

### 4. Run the Python file

```bash
python sales_analysis.py
```

## Key Learnings

- Data loading and cleaning using Pandas.
- Handling missing values and repeated headers.
- Data type conversion and feature engineering.
- Grouping and aggregating sales data.
- Exploratory Data Analysis (EDA).
- Creating visualizations using Matplotlib.
- Extracting business insights from real-world datasets.

## Conclusion

This project provided practical experience in analyzing sales data using Python. Through data cleaning, exploratory analysis, and visualization, meaningful insights were identified regarding monthly revenue trends, product performance, and city-wise sales.

The project strengthened my understanding of data analysis techniques and their applications in real-world business scenarios.