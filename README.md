# Vehicle insurance analysis

I wanted to see which customers showed interest in vehicle insurance. Out of 381,109 customers, 46,710 showed interest. That's **12.26%** of the list.

[Open the notebook](vehicle_insurance_project_notebook.ipynb) · [What the columns mean](data/README.md) · [Read the PDF report](vehicle_insurance_report.pdf)

## 1. Univariate analysis

I checked for missing values, duplicate rows and repeated customer IDs. I didn't find any, so I kept all the rows.

The [age chart](chart/How%20many%20customers%20are%20in%20each%20age%20group_.png) showed that 20–29 was the largest group, with 155,203 customers. I also noticed a spike in the [annual premium chart](chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png). The same value of 2,630 appeared 64,877 times. I couldn't tell why, so I left those values as they were.

## 2. Bivariate analysis

Did the largest age group also have the most interested customers?

I counted 6,374 interested customers aged 20–29. The 40–49 group was about half the size, but 16,319 of them showed interest. I compared the percentages to account for the difference in group size.

![Response rates by age group, highest at 21.24% for ages 40–49](chart/age_response.png)

## 3. Multivariate analysis

I first checked past vehicle damage on its own. Among customers who reported damage, 23.77% showed interest. Then I split each group by whether they already had vehicle insurance.

| Previously insured | Past damage | Customers | Interested | Response rate |
|---|---|---:|---:|---:|
| No | Yes | 182,491 | 45,642 | 25.01% |
| No | No | 23,990 | 910 | 3.79% |
| Yes | Yes | 9,922 | 86 | 0.87% |
| Yes | No | 164,706 | 72 | 0.04% |

[See the chart for previous insurance and vehicle damage](chart/damage_and_insurance.png)

I also compared sales channels 26 and 152. I first checked everyone in each channel. Then I looked only at customers who reported damage and had no previous insurance.

![Response rates for channels 26 and 152, overall and among customers with past damage and no previous insurance](chart/channel_response.png)

Within that group, 30.70% showed interest in channel 26 and 12.74% in channel 152. The median ages were 49 and 24, respectively. I couldn't tell from these figures how much of the difference came from the channel itself.

## What I found

About **one in four** customers with past damage and no previous insurance showed interest. This group made up 47.88% of the customer list and accounted for 97.71% of all interested customers.

I saw almost no difference when I grouped customers by how long they'd been with the insurer. The three response rates were 12.25%, 12.27% and 12.25%.

A 1 in `Response` means someone showed interest. The file doesn't tell me whether they bought a policy.

## Run the notebook

The [CSV](data/vehicle_insurance.csv) is already in the project. From the project folder, run

```bash
python -m pip install -r requirements.txt
python -m jupyterlab vehicle_insurance_project_notebook.ipynb
```

In Colab, open the notebook, upload `vehicle_insurance.csv` to the Files panel and select **Runtime → Run all**. The notebook saves [five charts](chart/README.md) in the project folder.
