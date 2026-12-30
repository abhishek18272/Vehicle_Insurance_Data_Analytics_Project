# Vehicle insurance charts

I made these six plots in the [notebook](../vehicle_insurance_project_notebook.ipynb). Running all the cells saves them in this folder.

| Analysis | Chart | What I noticed |
|---|---|---|
| Univariate | [Age and customer tenure](age_and_tenure.png) | Age peaked at 24. Tenure was fairly evenly spread from 10 to 299 days. |
| Univariate | [Annual premiums](Annual%20premiums%20up%20to%20the%2099th%20percentile.png) | A premium of 2,630 appeared 64,877 times. I kept all the rows and limited this plot to the 99th percentile. |
| Univariate | [Customers by age](How%20many%20customers%20are%20in%20each%20age%20group_.png) | I used quartiles to group ages. The largest group was 20–25, with 114,505 customers. |
| Bivariate | [Interest by age](age_response.png) | The 37–49 group had the highest response rate at 21.34%. |
| Multivariate | [Past damage and previous insurance](damage_and_insurance.png) | Among customers who reported damage, 25.01% showed interest without previous insurance and 0.87% with it. |
| Multivariate | [Sales channels 26 and 152](channel_response.png) | The response rate was higher in channel 26 both overall and within the group with past damage and no previous insurance. |

[How I calculated the rates](../data/README.md) · [Back to the analysis](../README.md)
