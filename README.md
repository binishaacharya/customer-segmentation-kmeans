# Customer segmentation with K-Means

**Binisha Acharya** · Interactive analysis of 200 mall customers

Do customers with similar incomes have similar spending scores? Two groups average about $87,000 in income, yet their mean scores differ by 65 points. The dashboard lets you inspect these groups and test how the pattern changes as you vary the number of clusters.

## Run locally

On Binisha’s Mac, double-click **Open Dashboard.command** in Finder. It uses the existing Anaconda installation and binds to localhost. Press Control+C in Terminal to stop the server.

For a new environment, open Terminal in this folder and run:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.headless=false
```

Open the local URL printed in Terminal. Run `python test_app.py` to check the models, charts, slider and record filter.

## Explore the dashboard

1. In **Segments**, select D and E. Compare their centers, then hover over points for individual scores.
2. In **Choosing K**, move the slider from four to six. Inertia drops from 108.92 to 65.57 to 55.06. The improvement slows after five.
3. In **Customer data**, choose one or more groups and download the filtered CSV. The export includes the original customer ID, group, income and score.

## Results at five clusters

| Group | Customers | Mean annual income ($k) | Mean score | Interpretation |
|---|---:|---:|---:|---|
| A | 22 | 25.7 | 79.4 | Lower income, higher score |
| B | 23 | 26.3 | 20.9 | Lower income, lower score |
| C | 81 | 55.3 | 49.5 | Largest group, near the middle |
| D | 39 | 86.5 | 82.1 | Higher income, higher score |
| E | 35 | 88.2 | 17.1 | Higher income, lower score |

## Method and limits

The original notebook, `k-maps.ipynb`, and its input, `Mall_Customers.csv`, are included unchanged. The notebook requires a Jupyter environment. The dashboard runs independently.

`segments.py` standardizes annual income and spending score, then runs scikit-learn K-Means with 10 initializations per K and a random seed of 42. It tests inertia for K = 1–10 and silhouette for K = 2–10. Five clusters gave the highest mean silhouette (0.555). Letters are ordered by mean income for each fit and can change meaning across fits.

The spending score is a rating from 1 to 100. It does not measure revenue, frequency or profitability. The sample cannot establish why the groups differ. Test any marketing hypothesis against new data before acting on it.
