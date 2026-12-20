# Vehicle Insurance Data Analysis

This is a mini-project on vehicle insurance customer data. I used Python to study which customers were interested in the insurance offer and how the company could use this information to plan its next campaign.

## Business problem

Suppose an insurance company cannot contact every customer in its database. Which customers should it approach first?

I compared customer groups based on their past insurance status, vehicle damage, age, annual premium and other information. For each group, I looked at the total number of customers, interested customers and response rate. This helped me identify a smaller group of customers for a possible follow-up campaign.

## Dataset

| Metric | Value |
| --- | ---: |
| Total customers | 381,109 |
| Original columns | 12 |
| Interested customers | 46,710 |
| Customers who did not show interest | 334,399 |
| Overall response rate | 12.26% |

The target column is `Response`. A value of 1 means the customer expressed interest in vehicle insurance, while 0 means the customer did not express interest. The dataset does not contain actual policy purchases or insurance claims.

See the [data dictionary](data/README.md) for the column descriptions and data source.

## Tools used

- **Python and pandas** for data cleaning, grouping and analysis.
- **Matplotlib** for data visualisation.
- **Jupyter Notebook / Google Colab** for running the analysis.

## How I approached the analysis

### 1. Data loading and cleaning

I used `head()`, `info()` and `describe()` to understand the dataset and check the columns. I also checked missing values, duplicate rows and repeated customer IDs. All three checks returned zero.

The IQR method flagged 10,320 annual premiums above 61,892.5. I kept these records because there was no evidence that the amounts were entered incorrectly. I also found that 64,877 customers had the same premium of 2,630, which would be worth checking with the data provider.

### 2. Measuring customer interest

I calculated the overall response rate and then used the same calculation within each customer group.

```python
interested = df["Response"].sum()
overall_rate = 100 * interested / len(df)
```

Since the target contains only 0s and 1s, the sum gives the number of interested customers. The percentage helps me compare groups with different numbers of customers.

### 3. Comparing customer groups

I used `groupby()` to compare response rates for previous insurance, vehicle damage, customer age, vehicle age, gender, driving licence, annual premium, region, policy sales channel and customer tenure.

I then looked at previous insurance and vehicle damage together to find a group that could be useful for the next campaign.

## Key findings

### Previous insurance and vehicle damage

| Previously insured | Past vehicle damage | Customers | Interested | Response rate |
| --- | --- | ---: | ---: | ---: |
| No | Yes | 182,491 | 45,642 | 25.01% |
| No | No | 23,990 | 910 | 3.79% |
| Yes | Yes | 9,922 | 86 | 0.87% |
| Yes | No | 164,706 | 72 | 0.04% |

![Response rates for previous insurance and vehicle damage groups](charts/damage_and_insurance.png)

Customers who reported damage and had no previous insurance had a response rate of 25.01%. I would consider this group first for a follow-up campaign.

| Historical campaign selection | Result |
| --- | ---: |
| Customers in the selected group | 182,491 |
| Share of all customers | 47.9% |
| Interested customers in the group | 45,642 |
| Share of all interested customers | 97.7% |
| Selected group response rate | 25.01% |
| Response rate compared with the full dataset | 2.04 times |
| Interested customers outside the group | 1,068 |

In this dataset, selecting this group would reduce the number of people contacted by about 52.1% and still cover 97.7% of the positive responses. This is a historical comparison using the observed data. It needs to be tested on new customers before using the rule in a real campaign.

### Other observations

| Factor | Finding |
| --- | --- |
| Customer age | Ages 20–29 had the largest group (155,203 customers), with a response rate of 4.11%. The 40–49 group had the highest response rate at 21.24%. |
| Vehicle age | Vehicles over two years old had the highest response rate (29.37%). The one-to-two-year group had the most interested customers (34,806). |
| Annual premium | The Pearson correlation between premium and response was 0.023, indicating very little linear association. |
| Region | Region 28 had 19,917 positive responses out of 106,415 customers (18.72%). |
| Sales channel | Channel 152 had 134,784 customers with a response rate of 2.86%. Channel 26 had 79,700 customers and a rate of 19.94%. |
| Gender | The observed response rates were 13.84% for men and 10.39% for women. Other differences between the groups may explain these rates. |
| Customer tenure | Response rates were close to 12.25% across the three tenure groups. |

## Business recommendation

I would start with a small campaign test based on past vehicle damage and previous insurance. I would compare a list selected using this rule with an equally sized random list, keeping the offer and contact method the same.

For the actual business decision, I would also want to know the cost of contact, how many interested customers purchase a policy, and the profit per policy. A group with a higher response rate may still bring less profit if it is more expensive to contact.

## Limitations

- The dataset records customer interest. It does not show sales, revenue, contact costs, policy counts, policy types or claims.
- Region and sales channel codes are anonymised, so their actual names are unknown.
- The results show associations in one dataset. They do not prove that vehicle damage, age or other variables caused the differences in response.
- There are no calendar dates to study seasonal trends. A new dataset or campaign test is needed to validate the targeting rule.

## Project files

```text
vehicle-insurance-analytics/
├── README.md
├── .gitignore
├── requirements.txt
├── vehicle_insurance_eda.ipynb
├── vehicle_insurance_report.md
├── vehicle_insurance_report.pdf
├── charts/
│   └── damage_and_insurance.png
└── data/
    ├── README.md
    └── vehicle_insurance.csv
```

- [Jupyter notebook](vehicle_insurance_eda.ipynb) - step-by-step Python code, output tables and charts.
- [Project report](vehicle_insurance_report.md) - summary of findings and conclusions.
- [PDF report](vehicle_insurance_report.pdf) - report for viewing or sharing.
- [Data dictionary](data/README.md) - explanation of every column.

## Run the project

### Option 1 - JupyterLab

Download or clone the repository and open a terminal in the project folder (where this README is located). Python 3.10 or later is recommended.

Create a virtual environment if you want to keep the project dependencies separate.

```bash
python -m venv .venv
```

On Windows PowerShell, activate it with `.\.venv\Scripts\Activate.ps1`. On macOS or Linux, use `source .venv/bin/activate`.

Install the required packages and launch JupyterLab.

```bash
python -m pip install -r requirements.txt
python -m jupyterlab vehicle_insurance_eda.ipynb
```

Open the notebook and choose **Run > Run All Cells**. The notebook expects the CSV at `data/vehicle_insurance.csv` and saves the response-rate chart in the `charts` folder.

### Option 2 - Google Colab

1. Open Google Colab and upload the notebook file.
2. In the Files panel, upload `vehicle_insurance.csv` from the `data` folder.
3. Change the CSV path in the first code cell to match the uploaded file.

   ```python
   csv_path = Path("/content/vehicle_insurance.csv")
   ```

4. Select **Runtime > Run all**.

## Data source

I used the vehicle insurance CSV supplied with the mini-project. The schema is described in the [Health Insurance Cross Sell Prediction dataset](https://www.kaggle.com/datasets/anmolkumar/health-insurance-cross-sell-prediction).

The project package contains the supplied CSV for reproducibility. See [data/README.md](data/README.md) for information on obtaining the data and checking its terms before publishing the CSV.
