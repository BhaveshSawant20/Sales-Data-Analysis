@'
# SalesPulse – Sales Data Analysis Dashboard

**Codomax Internship | Project 2**

SalesPulse is a Python-based sales analytics project that explores 2019 electronics sales data through a Jupyter Notebook and an interactive Streamlit dashboard.

The project combines data cleaning, exploratory data analysis, visualizations, and interactive filtering to examine sales performance across months, products, cities, and hours.

## Features

### Interactive Dashboard

The Streamlit dashboard contains six sections:

- **Overview:** High-level sales performance summary.
- **Monthly Sales:** Explore sales trends across the 12 months.
- **Product Analysis:** Examine product-level sales performance.
- **City Analysis:** Compare sales across cities.
- **Hourly Trends:** Explore sales activity by hour.
- **Data Explorer:** Inspect and filter sales transactions.

Dashboard filters allow users to select months, cities, and products.

### Data Analysis Notebook

The Jupyter Notebook covers:

- Loading and combining the monthly sales datasets.
- Data inspection and cleaning.
- Creating useful analytical columns.
- Exploring monthly, product, city, and hourly sales patterns.
- Visualizing findings using Matplotlib.

## Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook

## Project Structure

```text
Sales Data Analysis/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── Sales_Data_Analysis (1).ipynb
└── data/
    └── Electronic-Sales-Data/
        ├── Sales_January_2019.csv
        ├── Sales_February_2019.csv
        ├── Sales_March_2019.csv
        ├── Sales_April_2019.csv
        ├── Sales_May_2019.csv
        ├── Sales_June_2019.csv
        ├── Sales_July_2019.csv
        ├── Sales_August_2019.csv
        ├── Sales_September_2019.csv
        ├── Sales_October_2019.csv
        ├── Sales_November_2019.csv
        └── Sales_December_2019.csv