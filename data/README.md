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

## What the columns mean

| Column | How I used it |
|---|---|
| `id` | Checked for repeated customer IDs. |
| `Gender` | Compared the recorded Male and Female groups. |
| `Age` | Grouped ages from 20 to 85 into bands. |
| `Driving_License` | 1 means the customer has a licence and 0 means they don’t. |
| `Region_Code` | Compared 53 regions. The file doesn’t name them. |
| `Previously_Insured` | 1 means the customer already had vehicle insurance and 0 means they didn’t. |
| `Vehicle_Age` | Compared vehicles under one year old, one to two years old and over two years old. |
| `Vehicle_Damage` | Yes or No for past damage. |
| `Annual_Premium` | Compared annual premiums in the original units. |
| `Policy_Sales_Channel` | Compared 155 channels by customer count and response rate. |
| `Vintage` | Days with the insurer, ranging from 10 to 299. |
| `Response` | Used the sum for interested customers and the mean for the response rate. |

## Checks I made before grouping

I found no missing values, duplicate rows or repeated IDs in the 381,109 records. I treated channel and region codes as labels.

Premiums ranged from 2,630 to 540,165. The IQR rule flagged 10,320 values above 61,892.5. I kept them in the tables. I stopped the histogram at the 99th percentile so the rest of the distribution was easier to read.

I used the CSV supplied for the vehicle insurance mini-project. I haven’t verified permission to redistribute it. If you use a separate copy, check its terms and keep the `Response` column.

[Back to the analysis](../README.md) · [Open the notebook](../vehicle_insurance_project_notebook.ipynb)
