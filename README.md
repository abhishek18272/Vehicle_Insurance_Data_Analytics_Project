# Vehicle insurance analysis

If I could call only 10 out of 100 customers, who would I call first?

I started with two questions. Had the customer reported any vehicle damage? Did they already have vehicle insurance? Those two answers helped me narrow down the list. I then tried a model to see if I could make it shorter.

[Open my notebook](vehicle_insurance_project_notebook.ipynb) · [What the columns mean](data/README.md) · [Read the original report](vehicle_insurance_report.pdf)

## What I found

I checked 381,109 customers. Of these, 46,710 showed interest in vehicle insurance. A 1 in `Response` means the customer showed interest. The file doesn't say if they bought a policy.

I started with **univariate analysis**. I checked the counts, missing values and duplicates. The [20–29 age group](chart/How%20many%20customers%20are%20in%20each%20age%20group_.png) had the most customers. I also noticed that the [annual premium](chart/Annual%20premiums%20up%20to%20the%2099th%20percentile.png) was exactly 2,630 for 64,877 customers. I kept those rows because I couldn't tell if that was a mistake.

For **bivariate analysis**, I compared each column with `Response`. Only 4.11% of the 20–29 group showed interest. For [customers aged 40–49](chart/age_response.png), it was 21.24%.

For **multivariate analysis**, I looked at past damage and previous insurance together.

| Previously insured | Past damage | Customers | Interested | Response rate |
|---|---|---:|---:|---:|
| No | Yes | 182,491 | 45,642 | 25.01% |
| No | No | 23,990 | 910 | 3.79% |
| Yes | Yes | 9,922 | 86 | 0.87% |
| Yes | No | 164,706 | 72 | 0.04% |

The [first group](chart/damage_and_insurance.png) had 45,642 of the 46,710 interested customers. That's where I'd start. But there were still 182,491 people in that group, so I wanted a way to decide who to call first.

## Did the model help?

I kept 20% of the data for testing. I compared logistic regression and gradient boosting on the other 80%. Gradient boosting gave me better average precision, so I used it to rank the test customers.

I made two lists of the same size. My rule put customers with past damage and no previous insurance first. I shuffled customers with the same score using a fixed seed. The model put the highest probabilities first.

| Share of test customers | Calls | Interested using my rule | Interested using the model |
|---|---:|---:|---:|
| 10% | 7,622 | 1,918 | 2,979 |
| 50% | 38,111 | 9,136 | 9,237 |

![At 10% of the list, the model found 39 interested customers per 100 calls and my rule found 25](chart/call_list.png)

With the shorter list, the model found **1,061 more interested customers**. When I picked half the list, the difference was only 101. I'd try the model for a small follow-up and check how many people actually buy a policy.

## Run the notebook

The [CSV](data/vehicle_insurance.csv) is already here. From the project folder, run

```bash
python -m pip install -r requirements.txt
python -m jupyterlab vehicle_insurance_project_notebook.ipynb
```

In Colab, open the notebook and upload `vehicle_insurance.csv` and [model.py](model.py) to the Files panel. Select **Runtime → Run all**. The last code cell saves `vehicle_insurance.joblib`.

## Make a new call list

I can also train the model without opening the notebook.

```bash
python model.py train data/vehicle_insurance.csv --target Response --task classification --drop id Gender --categorical Region_Code Policy_Sales_Channel --output vehicle_insurance.joblib
```

I left out the customer number and gender. The region and channel numbers are labels, so I used `--categorical` for those columns.

For new customers, I need the same nine input columns. I can keep the ID to match the results back to each customer. I don't need `Response`.

```bash
python model.py predict vehicle_insurance.joblib new_customers.csv --top-percent 10 --output calls.csv
```

This saves the top 10% by probability, rounded down to a whole number of people with a minimum of one. I can leave out `--top-percent 10` to keep everyone in the original order. A customer can be high on the list even when the usual 0.5 cutoff gives a `prediction` of 0.

## Try another dataset

I can reuse [model.py](model.py) by training a new model on a labelled CSV. For example, if my file has a column called `Price`, I can predict a number with regression.

```bash
python model.py train fares.csv --target Price --task regression --output fare.joblib
python model.py predict fare.joblib new_trips.csv --output fares_predicted.csv
```

For categories like yes or no, I use `--task classification`. For two classes, the script prints which class the `probability` column refers to. For three or more classes it compares balanced accuracy. For regression it picks the model with the lower root mean squared error.

I use one row per independent example and leave out IDs and any columns that give away the answer. The script handles missing inputs and new categories. Dates, free text and time series need extra preparation. The insurance charts and findings belong to the original CSV.

I only open model files I trust and use the same package versions for training and prediction. I ran this project with Python 3.12, pandas 2.2.3, NumPy 2.3.5, scikit-learn 1.8.0 and joblib 1.5.3.

To run the tests, use `python -m unittest discover -s tests -v`.
