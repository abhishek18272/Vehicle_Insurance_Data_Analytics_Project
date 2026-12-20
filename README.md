# Dataset information

The analysis uses `vehicle_insurance.csv`, which contains 381,109 rows and 12 columns. Each row represents one customer.

The CSV was provided as part of the vehicle insurance EDA mini-project. Its column definitions match the [Health Insurance Cross Sell Prediction dataset](https://www.kaggle.com/datasets/anmolkumar/health-insurance-cross-sell-prediction).

## Data dictionary

| Column name | Meaning | Values or format |
| --- | --- | --- |
| `id` | Unique customer identifier | Integer |
| `Gender` | Customer gender as recorded in the file | Male, Female |
| `Age` | Customer age in years | 20–85 |
| `Driving_License` | Whether the customer has a driving licence | 0 = no, 1 = yes |
| `Region_Code` | Anonymised code for the customer region | 53 distinct codes |
| `Previously_Insured` | Whether the customer already has vehicle insurance | 0 = no, 1 = yes |
| `Vehicle_Age` | Age category of the vehicle | `< 1 Year`, `1-2 Year`, `> 2 Years` |
| `Vehicle_Damage` | Whether the customer's vehicle has been damaged in the past | Yes, No |
| `Annual_Premium` | Annual premium amount | Numeric, in the dataset's original units |
| `Policy_Sales_Channel` | Anonymised code identifying the outreach or sales channel | 155 distinct codes |
| `Vintage` | Number of days the customer has been associated with the insurer | 10–299 |
| `Response` | Whether the customer is interested in the vehicle insurance offer | 0 = no, 1 = yes |

## Data quality checks

- Missing values — 0
- Duplicate rows — 0
- Repeated customer IDs — 0
- Values above the upper premium IQR fence (61,892.5) — 10,320
- Minimum annual premium — 2,630
- Maximum annual premium — 540,165

The repeated and unusually high premium values were retained. Region and sales channel codes were treated as labels rather than numerical measures.

## Getting the dataset

The supplied CSV is included in the project package. The notebook reads it from `data/vehicle_insurance.csv`. If it is omitted from a public repository, obtain the labelled training CSV from the linked dataset or the course materials and save it under this name. The file must contain the `Response` column.

Permission to redistribute the supplied CSV publicly has not been verified. Check the original dataset's terms or course permission before publishing the data. The notebook, report and chart can be shared independently while users obtain the CSV from the source.
