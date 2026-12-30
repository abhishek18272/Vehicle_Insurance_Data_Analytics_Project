# Vehicle insurance analysis

I wanted to see which customers showed interest in vehicle insurance. Out of 381,109 customers, **46,710 showed interest (12.26%)**.

One group stood out. Customers who reported past vehicle damage and had no previous insurance made up **47.88% of all customers** but accounted for **97.71% of those who showed interest**.

In the [dataset](data/vehicle_insurance.csv), `Response` is 1 if the customer showed interest and 0 otherwise. The file doesn't tell me who bought a policy.

[Open the notebook](vehicle_insurance_project_notebook.ipynb) · [Column definitions and calculations](data/README.md) · [View all five charts](chart/README.md)

## 1. Univariate analysis

I looked at one column at a time. I found no missing values, duplicate rows or repeated customer IDs, so I kept all 381,109 rows.

### Which age group was the largest?

The 20–29 group had 155,203 customers. That's more than twice the size of the 40–49 group, which had 76,846.

![Customer counts across six age groups, with the largest group aged 20–29](chart/How%20many%20customers%20are%20in%20each%20age%20group_.png)

### Why is there a spike at the start of the premium chart?

The lowest annual premium was 2,630. I found that exact value **64,877 times**. The file doesn't explain why it appears so often.

![Annual premiums up to 72,963, with a spike at the lowest value of 2,630](chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png)

I stopped the chart at 72,963, the 99th percentile, so I could see the rest of the distribution more clearly. I kept the higher premiums in my calculations.

## 2. Bivariate analysis

I compared each column with `Response`. Since the groups were different sizes, I calculated the **response rate** by dividing the number of interested customers by the total number in that group and multiplying by 100.

### Did the largest age group show the most interest?

The 20–29 group had 6,374 interested customers (4.11%). The smaller 40–49 group had 16,319 interested customers and the highest response rate (21.24%).

![Response rates by age, from 4.11% for ages 20–29 to a peak of 21.24% for ages 40–49](chart/age_response.png)

<details>
<summary>See the customer counts and response rates for all six age groups</summary>

| Age group | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 20–29 | 155,203 | 6,374 | 4.11% |
| 30–39 | 54,253 | 10,856 | 20.01% |
| 40–49 | 76,846 | 16,319 | 21.24% |
| 50–59 | 48,034 | 8,497 | 17.69% |
| 60–69 | 29,023 | 3,325 | 11.46% |
| 70–89 | 17,750 | 1,339 | 7.54% |

</details>

### What about vehicle damage and vehicle age?

- Among customers who reported past damage, **23.77%** showed interest. For those without past damage, the rate was **0.52%**.
- Customers with vehicles over two years old had the highest response rate (29.37%). Customers with vehicles aged one to two years accounted for the most responses (34,806).

### Did the response rate change with time spent with the insurer?

| Time with the insurer | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 1–100 days | 119,817 | 14,680 | 12.25% |
| 101–200 days | 131,569 | 16,138 | 12.27% |
| 201–300 days | 129,723 | 15,892 | 12.25% |

I saw almost no difference. The highest and lowest rates were only 0.02 percentage points apart.

## 3. Multivariate analysis

### Did previous insurance make a difference among customers with past damage?

I split the customers into four groups using both previous insurance and vehicle damage. Among those who reported damage, **25.01%** showed interest if they had no previous insurance, compared with **0.87%** if they were already insured.

| Previously insured | Past damage | Customers | Interested | Response rate |
|---|---|---:|---:|---:|
| No | Yes | 182,491 | 45,642 | 25.01% |
| No | No | 23,990 | 910 | 3.79% |
| Yes | Yes | 9,922 | 86 | 0.87% |
| Yes | No | 164,706 | 72 | 0.04% |

![Response rates by previous insurance and vehicle damage, highest for customers with damage and no previous insurance](chart/damage_and_insurance.png)

The first row helped me understand why two percentages for the same group look so different.

- **25.01%** of customers in that group showed interest. I divided 45,642 by 182,491.
- **97.71%** of all interested customers came from that group. I divided the same 45,642 by 46,710.

### Did sales channels 26 and 152 reach similar customers?

I first compared everyone in each channel. Then I looked only at customers with past damage and no previous insurance. They made up 64.35% of channel 26 and 20.89% of channel 152.

![Channel 26 and 152 response rates were 19.94% and 2.86% overall, and 30.70% and 12.74% within the selected group](chart/channel_response.png)

Even within that group, the response rate was higher in channel 26 (30.70%) than in channel 152 (12.74%). The median age was 49 in channel 26 and 24 in channel 152. I couldn't tell from this comparison whether the channel itself explained the gap.

## What I found

The biggest group didn't always have the most responses. Customers aged 40–49 showed more interest than the larger 20–29 group. I saw a clear difference by previous insurance among people who reported vehicle damage. The response rate barely changed with time spent with the insurer.

## Run the notebook

I used Python, pandas and Matplotlib. The CSV is already in the project. From the project folder, run

```bash
python -m pip install -r requirements.txt
python -m jupyterlab vehicle_insurance_project_notebook.ipynb
```

In Colab, open the notebook, upload `vehicle_insurance.csv` to the Files panel and select **Runtime → Run all**. The notebook saves all five plots in the `chart` folder.
