# What counts as a response?

In [vehicle_insurance.csv](vehicle_insurance.csv), each row represents one customer. A 1 in `Response` means the customer showed interest in the offer. A 0 means they didn’t. There’s no field confirming a purchase.

I multiplied the mean of `Response` by 100 to get the percentage of customers who showed interest in each group. Here’s the calculation for customers who reported damage and had no previous insurance.

```python
df1 = df[(df["Previously_Insured"]==0) & (df["Vehicle_Damage"]=="Yes")]
round(df1["Response"].mean()*100,2)
```

Of the 182,491 customers in this group, 45,642 showed interest. I used different totals to answer the three questions below.

| Question | Calculation | Result |
|---|---:|---:|
| What percentage of all customers were in this group? | 182,491 / 381,109 × 100 | 47.88% |
| What percentage of this group showed interest? | 45,642 / 182,491 × 100 | 25.01% |
| What percentage of all interested customers were in this group? | 45,642 / 46,710 × 100 | 97.71% |

## How I compared sales channels

I checked all customers in each channel first. Then I used the same filter as above to compare customers with past damage and no previous insurance.

| Channel | All customers | Interested overall | Customers in the group | Interested in the group | Median age in the group |
|---|---:|---:|---:|---:|---:|
| 26 | 79,700 | 15,891 (19.94%) | 51,284 | 15,744 (30.70%) | 49 |
| 152 | 134,784 | 3,858 (2.86%) | 28,156 | 3,586 (12.74%) | 24 |

In channel 26, 15,744 of the 51,284 customers who met both conditions showed interest. That's the 30.70% in the [channel chart](../chart/channel_response.png). The median ages show that the two groups still differed after I applied the filter.

## What the columns mean

| Column | How I used it |
|---|---|
| `id` | Checked for repeated customer IDs. |
| `Gender` | Compared the recorded Male and Female groups. |
| `Age` | Customer age in years, ranging from 20 to 85. |
| `Driving_License` | 1 means the customer has a licence and 0 means they don’t. |
| `Region_Code` | Compared 53 regions. The file doesn’t name them. |
| `Previously_Insured` | 1 means the customer already had vehicle insurance and 0 means they didn’t. |
| `Vehicle_Age` | Compared vehicles under one year old, one to two years old and over two years old. |
| `Vehicle_Damage` | Yes or No for past damage. |
| `Annual_Premium` | Compared annual premiums in the original units. |
| `Policy_Sales_Channel` | Compared 155 channels by customer count and response rate. |
| `Vintage` | Customer tenure in days. I used `Tenure_Days` in the notebook and kept `Vintage` in the CSV. Tenure ranged from 10 to 299 days. |
| `Response` | The sum counts interested customers. The mean multiplied by 100 gives the response rate as a percentage. |

## How I used `pd.cut`

I checked the [age and tenure distributions](../chart/age_and_tenure.png) and the [premium histogram](../chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png) first.

| Column | How I chose the cutoffs | Groups in the notebook |
|---|---|---|
| Age | The 25th, 50th and 75th percentiles | 20–25, 26–36, 37–49, 50–85 years |
| Annual premium | The same percentiles, using every premium | 2,630–24,405, 24,406–31,669, 31,670–39,400, 39,401–540,165 |
| Customer tenure | Three equal widths across the observed range | 10–106, 107–202, 203–299 days |

I included the lowest value. Each group also includes its upper limit. For example, everyone aged 25 is in the first age group. I labelled each group with the lowest and highest values I found in it.

## Checks I made before grouping

I found no missing values, duplicate rows or repeated IDs in the 381,109 records. I treated channel and region codes as labels.

Premiums ranged from 2,630 to 540,165. The IQR rule flagged 10,320 values above 61,892.5. I kept them in the tables. I stopped the [histogram](../chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png) at the 99th percentile (72,963) so the rest of the distribution was easier to read.

I used the CSV supplied for the vehicle insurance mini-project. I haven’t verified permission to redistribute it. If you use a separate copy, check its terms and keep the `Response` column.

[Back to the analysis](../README.md) · [Open the notebook](../vehicle_insurance_project_notebook.ipynb) · [View the charts](../chart/README.md)
