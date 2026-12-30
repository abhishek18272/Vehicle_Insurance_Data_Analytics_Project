# Vehicle insurance analysis

I used pandas and Matplotlib in Python to see which customers showed interest in vehicle insurance.

In the [dataset](data/vehicle_insurance.csv), `Response` is 1 if the customer was interested and 0 otherwise. I added up the 1s and got 46,710 interested customers out of 381,109. That gives an overall response rate of **12.26%**. The file doesn't say who bought a policy.

[Notebook](vehicle_insurance_project_notebook.ipynb) · [What the columns mean](data/README.md) · [Charts](chart/README.md)

## 1. Univariate analysis

I checked for missing values, duplicate rows and repeated customer IDs. I didn't find any, so I kept all the rows.

### Customer age and tenure

I plotted the data before deciding how to group it. The CSV calls customer tenure `Vintage`. I renamed it `Tenure_Days` in the notebook because it measures how many days each person had been a customer of the insurer.

![The age chart peaks at 24 and again around 43. The tenure chart covers 10 to 299 days.](chart/age_and_tenure.png)

The most common age was 24. The count dropped after that and went up again around 43. Customer tenure ranged from 10 to 299 days.

### Annual premium

The first bar caught my eye, so I checked how often each premium appeared. The lowest premium, 2,630, came up 64,877 times. The file doesn't explain why.

![Annual premiums up to 72,963, with a spike at the lowest value of 2,630](chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png)

I stopped the chart at 72,963 (the 99th percentile) to make it easier to read. I kept the higher premiums in my calculations.

### How I chose the groups

I looked at the charts first and used `pd.cut` to make the groups.

- I split customers in their twenties into 20–24 and 25–29 because the count dropped after 24. I used ten-year groups after that and kept everyone aged 60 and above together.
- I kept the premium of 2,630 separate since it came up so often. The next peak was around 30,000, so I used 25,000 and 35,000 as cutoffs. The bars got much shorter after 50,000, so I put higher premiums in one group.
- I didn't see a clear break in the tenure chart. I chose 30, 90 and 180 days because they're close to one, three and six months.

![Customer counts for six age groups. The largest group is 20–24 with 93,869 customers.](chart/How%20many%20customers%20are%20in%20each%20age%20group_.png)

There were 93,869 customers aged 20–24 and 61,334 aged 25–29.

### Other columns

I counted the customers in each category. For example, vehicle age already had three groups. Region and sales channel codes are labels, so I kept them as they were. I used customer IDs only to check for duplicates.

## 2. Bivariate analysis

### Which age group showed the most interest?

The 20–24 group had the most customers, but only 3.53% showed interest. For ages 25–29, the rate was 4.99%.

The 40–49 group had the most interested customers (16,319) and the highest response rate (21.24%).

![Response rates by age, from 3.53% for ages 20–24 to a peak of 21.24% for ages 40–49](chart/age_response.png)

<details>
<summary>See the numbers for each age group</summary>

| Age group | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 20–24 | 93,869 | 3,313 | 3.53% |
| 25–29 | 61,334 | 3,061 | 4.99% |
| 30–39 | 54,253 | 10,856 | 20.01% |
| 40–49 | 76,846 | 16,319 | 21.24% |
| 50–59 | 48,034 | 8,497 | 17.69% |
| 60+ | 46,773 | 4,664 | 9.97% |

</details>

### Past damage and vehicle age

Of the customers who reported past damage, 23.77% showed interest. For customers without past damage, it was just 0.52%.

Customers with vehicles over two years old had the highest response rate (29.37%). The largest number of interested customers (34,806) had vehicles that were one to two years old.

### Annual premium and interest

I noticed that 13.11% of customers with a premium of 2,630 showed interest. In the next group, only 9.19% did. The highest rate was 15.21% for premiums above 50,000.

<details>
<summary>See the numbers for each premium group</summary>

| Annual premium | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 2,630 | 64,877 | 8,505 | 13.11% |
| 2,631–25,000 | 36,086 | 3,316 | 9.19% |
| 25,001–35,000 | 135,366 | 14,674 | 10.84% |
| 35,001–50,000 | 112,576 | 15,316 | 13.61% |
| Over 50,000 | 32,204 | 4,899 | 15.21% |

</details>

### Customer tenure

| Customer tenure | Customers | Interested | Response rate |
|---|---:|---:|---:|
| Up to 30 days | 27,526 | 3,404 | 12.37% |
| 31–90 days | 79,130 | 9,730 | 12.30% |
| 91–180 days | 118,265 | 14,406 | 12.18% |
| Over 180 days | 156,188 | 19,170 | 12.27% |

The gap between the highest and lowest rates was only 0.19 percentage points.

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

Among customers who reported damage, 25.01% showed interest if they had no previous vehicle insurance. For those who already had vehicle insurance, the rate was 0.87%.

### Sales channels 26 and 152

Channel 26 had a higher response rate than channel 152. I wanted to see if the two channels had similar customers.

Customers with past damage and no previous insurance made up 64.35% of channel 26 and 20.89% of channel 152.

![Channel 26 and 152 response rates were 19.94% and 2.86% overall, and 30.70% and 12.74% within the selected group](chart/channel_response.png)

When I looked at just this group, the rates were 30.70% for channel 26 and 12.74% for channel 152. The median age in this group was 49 for channel 26 and 24 for channel 152. I can't tell how much of the gap was due to the channel itself.

## What I found

I saw a bigger difference in interest across age groups than across tenure groups. Customers aged 40–49 had the highest response rate (21.24%). The four tenure groups ranged from 12.18% to 12.37%.

Customers with past damage and no previous vehicle insurance made up 47.88% of the full dataset. Among the 46,710 interested customers, 45,642 were in this group. That's **97.71%**.

## Run the notebook

The CSV is already in the project. Open a terminal in the project folder and run

```bash
python -m pip install -r requirements.txt
python -m jupyterlab vehicle_insurance_project_notebook.ipynb
```

In Colab, open the notebook, upload `vehicle_insurance.csv` to the Files panel and select **Runtime → Run all**. The notebook saves all six plots in the `chart` folder.
