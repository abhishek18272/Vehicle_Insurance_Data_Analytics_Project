# Vehicle insurance analysis

I used pandas and Matplotlib in Python to see which customers showed interest in vehicle insurance.

In the [dataset](data/vehicle_insurance.csv), `Response` is 1 if the customer was interested and 0 otherwise. I added up the 1s and got **46,710 out of 381,109 customers (12.26%)**. The file doesn't say who bought a policy.

[Notebook](vehicle_insurance_project_notebook.ipynb) · [What the columns mean](data/README.md) · [Charts](chart/README.md)

## 1. Univariate analysis

I checked for missing values, duplicate rows and repeated customer IDs. I didn't find any, so I kept all the rows.

### Customer age

The largest age group was 20–29, with 155,203 customers. That's more than twice the number of customers aged 40–49 (76,846).

![Customer counts across six age groups, with the largest group aged 20–29](chart/How%20many%20customers%20are%20in%20each%20age%20group_.png)

### Annual premium

The first bar caught my eye, so I checked how often each premium appeared. The lowest premium, 2,630, came up 64,877 times. The file doesn't explain why.

![Annual premiums up to 72,963, with a spike at the lowest value of 2,630](chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png)

I stopped the chart at 72,963 (the 99th percentile) to make it easier to read. I kept the higher premiums in my calculations.

## 2. Bivariate analysis

### Which age group showed the most interest?

The age groups were different sizes, so I compared percentages. For example, 6,374 of the 155,203 customers aged 20–29 showed interest. That's 4.11%.

The 40–49 group was about half the size, but 16,319 customers showed interest. It had the highest response rate at 21.24%.

![Response rates by age, from 4.11% for ages 20–29 to a peak of 21.24% for ages 40–49](chart/age_response.png)

<details>
<summary>See the numbers for each age group</summary>

| Age group | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 20–29 | 155,203 | 6,374 | 4.11% |
| 30–39 | 54,253 | 10,856 | 20.01% |
| 40–49 | 76,846 | 16,319 | 21.24% |
| 50–59 | 48,034 | 8,497 | 17.69% |
| 60–69 | 29,023 | 3,325 | 11.46% |
| 70–89 | 17,750 | 1,339 | 7.54% |

</details>

### Vehicle damage and age

Of the customers who reported past damage, 23.77% showed interest. For customers without past damage, it was just 0.52%.

Customers with vehicles over two years old had the highest response rate (29.37%). The largest number of interested customers (34,806) had vehicles that were one to two years old.

### Time with the insurer

I grouped customers by how many days they'd been with the insurer. The highest and lowest response rates were just 0.02 percentage points apart.

| Time with the insurer | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 1–100 days | 119,817 | 14,680 | 12.25% |
| 101–200 days | 131,569 | 16,138 | 12.27% |
| 201–300 days | 129,723 | 15,892 | 12.25% |

## 3. Multivariate analysis

### Past damage and previous insurance

I grouped customers by whether they had reported damage and whether they already had vehicle insurance.

| Previously insured | Past damage | Customers | Interested | Response rate |
|---|---|---:|---:|---:|
| No | Yes | 182,491 | 45,642 | 25.01% |
| No | No | 23,990 | 910 | 3.79% |
| Yes | Yes | 9,922 | 86 | 0.87% |
| Yes | No | 164,706 | 72 | 0.04% |

![Response rates by previous insurance and vehicle damage, highest for customers with damage and no previous insurance](chart/damage_and_insurance.png)

Among customers who reported damage, about one in four without previous insurance showed interest (25.01%). For those who already had insurance, the rate was 0.87%.

### Sales channels 26 and 152

Channel 26 had a higher response rate than channel 152. I wanted to see if they reached similar customers.

Customers with past damage and no previous insurance made up 64.35% of channel 26 and 20.89% of channel 152.

![Channel 26 and 152 response rates were 19.94% and 2.86% overall, and 30.70% and 12.74% within the selected group](chart/channel_response.png)

When I looked at just this group, the rates were 30.70% for channel 26 and 12.74% for channel 152. The median age in this group was 49 for channel 26 and 24 for channel 152. I can't tell how much of the gap was due to the channel itself.

## What I found

When I counted everyone, the 20–29 age group was the largest. When I counted only interested customers, the 40–49 group came first.

I did the same check for past damage and previous insurance. Customers with past damage and no previous insurance made up 47.88% of the full dataset. Among the 46,710 interested customers, 45,642 were in this group. That's **97.71%**.

## Run the notebook

The CSV is already in the project. Open a terminal in the project folder and run

```bash
python -m pip install -r requirements.txt
python -m jupyterlab vehicle_insurance_project_notebook.ipynb
```

In Colab, open the notebook, upload `vehicle_insurance.csv` to the Files panel and select **Runtime → Run all**. The notebook saves all five plots in the `chart` folder.
