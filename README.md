# Vehicle insurance analysis

I used pandas and Matplotlib in Python to see which customers showed interest in vehicle insurance.

In the [dataset](data/vehicle_insurance.csv), `Response` is 1 if the customer was interested and 0 otherwise. I added up the 1s and got 46,710 interested customers out of 381,109. That gives an overall response rate of **12.26%**. The file doesn't say who bought a policy.

[Notebook](vehicle_insurance_project_notebook.ipynb) · [What the columns mean](data/README.md) · [Charts](chart/README.md)

## 1. Univariate analysis

I checked for missing values, duplicate rows and repeated customer IDs. I didn't find any, so I kept all the rows.

### Customer age and tenure

I plotted the data before deciding how to group it. The CSV calls customer tenure `Vintage`. I renamed it `Tenure_Days` in the notebook because it measures how many days each person had been a customer of the insurer.

![Ages peak at 24. Customer tenure is spread fairly evenly across the 10-day groups.](chart/age_and_tenure.png)

The most common age was 24. Customer tenure ranged from 10 to 299 days, with roughly the same number of customers in each 10-day group.

### Annual premium

The first bar caught my eye, so I checked how often each premium appeared. The lowest premium, 2,630, came up 64,877 times. The file doesn't explain why.

![Annual premiums up to 72,963, with a spike at the lowest value of 2,630](chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png)

I stopped the chart at 72,963 (the 99th percentile) to make it easier to read. I kept the higher premiums in my calculations.

### How I chose the groups

I used `pd.cut` for age, premium and tenure. I picked the cutoffs from the distributions above before comparing response rates.

- For age, I used the quartiles (25, 36 and 49 years). That gave me a narrower group for customers in their early twenties.
- For annual premium, I used the quartiles from the full dataset (24,405, 31,669 and 39,400). This gave me four groups of similar size despite the high premiums.
- For customer tenure, I used `bins=3` to split the fairly even distribution into three equal intervals.

![Customer counts for the four age groups, with 114,505 customers aged 20–25](chart/How%20many%20customers%20are%20in%20each%20age%20group_.png)

The age groups aren't exactly the same size. For example, 20,636 customers were 25 years old. I kept them all in the first group.

### Other columns

I counted the customers in each category. For example, vehicle age already had three groups. Region and sales channel codes are labels, so I kept them as they were. I used customer IDs only to check for duplicates.

## 2. Bivariate analysis

### Which age group showed the most interest?

The 20–25 group had the most customers. Of the 114,505 people in this group, 4,047 showed interest (3.53%).

The 37–49 group had the most interested customers (20,152) and the highest response rate (21.34%).

![Response rates by age, from 3.53% for ages 20–25 to a peak of 21.34% for ages 37–49](chart/age_response.png)

<details>
<summary>See the numbers for each age group</summary>

| Age group | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 20–25 | 114,505 | 4,047 | 3.53% |
| 26–36 | 77,373 | 9,350 | 12.08% |
| 37–49 | 94,424 | 20,152 | 21.34% |
| 50–85 | 94,807 | 13,161 | 13.88% |

</details>

### Past damage and vehicle age

Of the customers who reported past damage, 23.77% showed interest. For customers without past damage, it was just 0.52%.

Customers with vehicles over two years old had the highest response rate (29.37%). The largest number of interested customers (34,806) had vehicles that were one to two years old.

### Annual premium and interest

The response rate dipped from 11.82% to 10.44% between the first two groups, then rose to 12.20% and 14.57%.

<details>
<summary>See the numbers for each premium group</summary>

| Annual premium | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 2,630–24,405 | 95,283 | 11,261 | 11.82% |
| 24,406–31,669 | 95,286 | 9,945 | 10.44% |
| 31,670–39,400 | 95,263 | 11,625 | 12.20% |
| 39,401–540,165 | 95,277 | 13,879 | 14.57% |

</details>

### Customer tenure

| Customer tenure | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 10–106 days | 127,770 | 15,636 | 12.24% |
| 107–202 days | 126,225 | 15,513 | 12.29% |
| 203–299 days | 127,114 | 15,561 | 12.24% |

The gap between the highest and lowest rates was only about 0.05 percentage points.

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

I saw a bigger difference in interest across age groups than across tenure groups. Among the four age groups, customers aged 37–49 had the highest response rate. All three tenure groups were close to 12.25%.

Customers with past damage and no previous vehicle insurance made up 47.88% of the full dataset. Among the 46,710 interested customers, 45,642 were in this group. That's **97.71%**.

## Run the notebook

The CSV is already in the project. Open a terminal in the project folder and run

```bash
python -m pip install -r requirements.txt
python -m jupyterlab vehicle_insurance_project_notebook.ipynb
```

In Colab, open the notebook, upload `vehicle_insurance.csv` to the Files panel and select **Runtime → Run all**. The notebook saves all six plots in the `chart` folder.
