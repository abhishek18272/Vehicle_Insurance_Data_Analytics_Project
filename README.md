# Vehicle insurance analysis

If I could follow up with only half the customers on this list, who would I contact first?

I started with 381,109 customers. Of those, 46,710 showed interest in vehicle insurance. When I grouped them by previous insurance and vehicle damage, I found that **45,642 of those 46,710 interested customers fell into one group**.

[Open the notebook](vehicle_insurance_project_notebook.ipynb) · [Read the PDF report](vehicle_insurance_report.pdf) · [How I read the data](data/README.md)

## Why I checked both columns

My first check was vehicle damage. Among customers who reported past damage, 23.77% showed interest. For everyone else, it was 0.52%.

Then I split each group by whether the customer already had vehicle insurance.

| Previously insured | Past damage | Customers | Interested | Response rate |
|---|---|---:|---:|---:|
| No | Yes | 182,491 | 45,642 | 25.01% |
| No | No | 23,990 | 910 | 3.79% |
| Yes | Yes | 9,922 | 86 | 0.87% |
| Yes | No | 164,706 | 72 | 0.04% |

![Response rates by past damage for customers with and without previous insurance](chart/damage_and_insurance.png)

The first group made up **47.88% of the customer list** and accounted for **97.71% of the people who showed interest**. I’d start there for a small follow-up test. I’d also track how many people actually bought a policy, since the file only records interest.

## Did the biggest groups get the most responses?

Customers aged 20–29 made up the [largest age group](chart/How%20many%20customers%20are%20in%20each%20age%20group_.png). Of those 155,203 customers, 6,374 showed interest. The 40–49 group was about half the size and had 16,319 interested customers.

I saw a similar pattern when I looked at sales channels.

| Channel | Customers | Interested | Response rate |
|---|---:|---:|---:|
| 152 | 134,784 | 3,858 | 2.86% |
| 26 | 79,700 | 15,891 | 19.94% |

I’d check how many people in each channel had previous insurance and past damage before moving any budget. The two channels may have reached very different groups.

## What I’d check next

The [premium histogram](chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png) has a spike at 2,630. That exact value appears 64,877 times. I’d ask how the company records premiums before treating it as a common price.

I also grouped customers by how long they’d been with the insurer. The response rates were 12.25%, 12.27% and 12.25%. That gave me little reason to prioritise one of those groups.

## Run the notebook

The [CSV](data/vehicle_insurance.csv) is already in the project. Open a terminal in the project folder and run

```bash
python -m pip install -r requirements.txt
python -m jupyterlab vehicle_insurance_project_notebook.ipynb
```

In Colab, open the notebook, upload `vehicle_insurance.csv` to the Files panel and select **Runtime → Run all**. The notebook saves three plots in [chart/](chart/).
