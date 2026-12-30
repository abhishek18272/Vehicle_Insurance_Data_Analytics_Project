# What counts as a response?

In [vehicle_insurance.csv](vehicle_insurance.csv), each row represents one customer. A 1 in `Response` means the customer showed interest in the offer. A 0 means they didn’t. There’s no field confirming a purchase.

I used the mean of that column to compare groups of different sizes. Here’s the calculation for customers who reported damage and had no previous insurance.

```python
df1 = df[(df["Previously_Insured"]==0) & (df["Vehicle_Damage"]=="Yes")]
round(df1["Response"].mean()*100,2)
```

That gives 25.01%. The same 45,642 people account for 97.71% of all interested customers. The difference is which group I divide by.

| Question | Calculation | Result |
|---|---:|---:|
| How much of the customer list is in this group? | 182,491 / 381,109 | 47.88% |
| How many people in the group showed interest? | 45,642 / 182,491 | 25.01% |
| How much of the total interest came from this group? | 45,642 / 46,710 | 97.71% |

## How I compared sales channels

I checked all customers in each channel first. Then I used the same filter as above to compare customers with past damage and no previous insurance.

| Channel | All customers | Interested overall | Customers in the group | Interested in the group | Median age in the group |
|---|---:|---:|---:|---:|---:|
| 26 | 79,700 | 15,891 (19.94%) | 51,284 | 15,744 (30.70%) | 49 |
| 152 | 134,784 | 3,858 (2.86%) | 28,156 | 3,586 (12.74%) | 24 |

For example, I divided 15,744 by 51,284 to get the 30.70% shown in the [channel chart](../chart/channel_response.png). The median ages show that the two groups still differed after I applied the filter.

## What the columns mean

| Column | How I used it |
|---|---|
| `id` | Checked for repeated customer IDs. |
| `Gender` | Compared the recorded Male and Female groups. |
| `Age` | Grouped ages into 20-29, 30-39, 40-49, 50-59, 60-69 and 70-89. The oldest customer was 85. |
| `Driving_License` | 1 means the customer has a licence and 0 means they don’t. |
| `Region_Code` | Compared 53 regions. The file doesn’t name them. |
| `Previously_Insured` | 1 means the customer already had vehicle insurance and 0 means they didn’t. |
| `Vehicle_Age` | Compared vehicles under one year old, one to two years old and over two years old. |
| `Vehicle_Damage` | Yes or No for past damage. |
| `Annual_Premium` | Compared annual premiums in the original units. |
| `Policy_Sales_Channel` | Compared 155 channels by customer count and response rate. |
| `Vintage` | Grouped days with the insurer into 1-100, 101-200 and 201-300. The actual values ranged from 10 to 299. |
| `Response` | Used the sum for interested customers and the mean for the response rate. |

## Checks I made before grouping

I found no missing values, duplicate rows or repeated IDs in the 381,109 records. I treated channel and region codes as labels.

Premiums ranged from 2,630 to 540,165. The IQR rule flagged 10,320 values above 61,892.5. I kept them in the tables. I stopped the [histogram](../chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png) at the 99th percentile (72,963) so the rest of the distribution was easier to read.

I used the CSV supplied for the vehicle insurance mini-project. I haven’t verified permission to redistribute it. If you use a separate copy, check its terms and keep the `Response` column.

[Back to the analysis](../README.md) · [Open the notebook](../vehicle_insurance_project_notebook.ipynb) · [Read the PDF report](../vehicle_insurance_report.pdf)
