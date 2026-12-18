# Customer Segmentation with K-Means

A Streamlit app that groups customers into segments using K-Means clustering. Upload any customer dataset, pick the columns to segment on, and the app finds the number of clusters automatically and plots the result.

## How it works

1. **Upload** a CSV or Excel file. The first column is used as the row index (for example a customer ID).
2. **Select at least two columns** to segment on. Categorical columns are one-hot encoded automatically.
3. The app runs the **elbow method** for K = 1 to 10 and uses the `kneed` library to detect the elbow point, which gives the number of clusters.
4. **K-Means** is fitted with that K and every customer gets a segment label.
5. The segments are shown as a scatter chart of the first two selected columns, coloured by cluster.

## Sample data

- `datasets/Mall_Customers.csv`: 200 mall customers with Gender, Age, Annual Income (k$) and Spending Score (1-100)
- `datasets/customer_data.xlsx`: the same customers as an Excel file

Try it with *Annual Income (k$)* and *Spending Score (1-100)* to see the customer groups.

## Run it locally

```bash
git clone https://github.com/<your-username>/customer-segmentation-kmeans.git
cd customer-segmentation-kmeans
python -m venv venv
venv\Scripts\activate        # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
streamlit run app.py
```

## Project structure

```
customer-segmentation-kmeans/
├── app.py            # Streamlit app
├── elbow.py          # picks the number of clusters (elbow method + kneed)
├── assets/           # logo
├── datasets/         # sample customer data
└── requirements.txt
```

**Tech stack:** Python, Pandas, Scikit-learn, kneed, Streamlit

## Author

**Gautam Bodhani**, Ahmedabad, Gujarat  
[bodhanigautam02@gmail.com](mailto:bodhanigautam02@gmail.com)
