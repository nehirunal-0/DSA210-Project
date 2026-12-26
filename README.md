# DSA210-Project
# Veganomics: Building Muscle on a Vegan Student Budget

**DSA210 Term Project, Fall 2026** · Status: data collection in progress

## Motivation

This is my last year at university, and I started the semester with two fitness goals: **gain muscle** and **feel good**.

There was one big problem: **I'm vegan!**

Getting enough protein is already a challenge on a vegan diet. As a student, I quickly ran into a second problem: it is also **expensive**. The cheap options, such as chickpeas, beans and lentils, often take time to cook and fill me up before I reach my target. Many of the convenient ones, such as tofu, seitan and vegan chicken, are hard on my budget.

So I decided to run my DSA210 project in parallel with this personal challenge. I diversified my protein sources, set a target of about **90 g of protein per day** for muscle growth, and turned my own diet into a dataset. I separate every protein source into two groups:

| Group | What it includes |
| --- | --- |
| **Traditional** | Chickpeas, beans, lentils, peas, chickpea flour |
| **Alternative** | Tofu, tempeh, seitan, soy mince, soy milk, protein powder and bars, vegan meat, lentil pasta |

Grains such as bulgur, buckwheat and oats are labeled *Other*. They count toward total protein but not toward the traditional/alternative mix.

> **Main question:** With limited money, time and appetite, which mix of traditional and alternative vegan protein sources gets me closest to 90 g of protein a day?

## Research Questions

### Q1. Does my protein intake change with the traditional/alternative mix?
On days when more of my portions come from traditional sources, do I eat less protein in total?

- **Hypothesis:** Daily protein decreases as the traditional share increases, because legumes are more filling per gram of protein.
- **Null hypothesis:** There is no association between the traditional share and daily protein.
- **Variables:** traditional share of portions (%), total daily protein (g)

### Q2. What does 10 g of protein really cost?
For each food, how much **money (TL)**, **preparation time (min)** and **food volume (g)** do I need for 10 g of protein? Which group wins on each one?

- **Hypothesis:** Traditional sources are cheaper, while alternative sources need less time and less volume.
- **Variables:** price, preparation time, portion size and protein per portion

### Q3. What is the optimal mix?
If I keep my daily budget, preparation time and food volume at realistic limits, which traditional/alternative ratio gives the most protein? Can I reach 90 g, and which limit stops me first?

- **Hypothesis:** A mix of both groups beats using only one of them.
- **Variables:** all of the variables in Q2, plus my daily limits

### Q4. Do I eat more protein on active days?
Is my protein intake higher on days when I walk more or train?

- **Hypothesis:** Protein intake is higher on training days and on days with more steps.
- **Null hypothesis:** Protein intake does not differ with activity.
- **Variables:** daily steps, walking distance, training (yes/no), training duration, daily protein

### Q5. Does activity affect my appetite?
Do I feel hungrier on active days, and do I feel fuller on days with more traditional protein?

- **Hypothesis:** Appetite increases with activity, and fullness increases with the traditional share.
- **Variables:** appetite score (1–5), fullness score (1–5), steps, training, traditional share

### Q6. How much does eating out change the picture?
How does the price of the same type of protein change between home cooking and the campus cafe or delivery?

- **Hypothesis:** Eating out saves preparation time but costs much more per 10 g of protein.
- **Variables:** place (home / cafe / delivery), price, preparation time, protein

## A First Look at the Ingredients

These values are calculated directly from my ingredient guide. They describe the foods, not my diet.

| For 10 g of protein | Group | Price (TL) | Preparation (min) | Food (g) |
| --- | --- | ---: | ---: | ---: |
| Soy mince | Alternative | 10 | 6 | 58 |
| Lentil soup, home | Traditional | 11 | 17 | 278* |
| Boiled chickpeas, home | Traditional | 45 | 4 | 113 |
| Bean stew, home | Traditional | 48 | 21 | 171 |
| Seitan | Alternative | 54 | 4 | 36 |
| Tofu | Alternative | 80 | 10 | 80 |
| Chickpea stew, cafe | Traditional | 150 | 0 | 188 |

*\*Soup is measured in ml, treated as grams.*

Tofu costs almost twice as much as home-boiled chickpeas for the same protein. But "alternative" does not always mean expensive: soy mince is the cheapest item in this table. That is why I compare individual foods as well as the two groups.

## Data

| Data | What it contains | Source |
| --- | --- | --- |
| **Ingredient guide** | 33 protein foods: group, portion, protein, preparation time, price | Product labels, USDA FoodData Central, online store prices, cafe prices and my own estimates |
| **Meal records, 30 Nov – 25 Dec** | Meals, places, foods, portions and daily protein | Generated from my typical eating habits (see the note below) |
| **Meal records, from 26 Dec** | The same fields, plus appetite and fullness scores | My own daily entries |
| **Steps** | Daily steps and walking distance | My iPhone Health app export |
| **Training log** | Type, duration and approximate calories of each session | My own entries |


## Methods

1. **Cleaning and merging:** Join the meals with the ingredient guide by food number, then join steps and training by date.
2. **Exploratory analysis:** Daily protein against the 90 g target, the traditional/alternative split, and the most common foods and places.
3. **Q1, Q4, Q5:** Scatter plots and Spearman correlation. Training and rest days are compared with a permutation test, which suits a small sample.
4. **Q2, Q6:** Price, time and volume per 10 g of protein, compared by food, group and place.
5. **Q3:** Linear programming. For each mix from 0% to 100% traditional, find the highest protein possible within my budget, time and volume limits.

## Repository Contents

| File | Description | Status |
| --- | --- | --- |
| `README.md` | Project overview, questions, methods and results | Ready |
| `(01)-My_Vegan_High_Protein_Ingredients.xlsx` | Ingredient guide | Ready |
| `(02)-30Nov-25Dec Meal Records.xlsx` | Meals generated from my typical habits, with daily protein totals | Ready |
| `(03)-26Dec-01Jan Meal Records.xlsx` | Daily meal log with appetite and fullness scores | Planned |
| `(04)-Training_Log.xlsx` | Training sessions | Planned |
| `(05)-Daily_Steps.csv` | Daily steps and walking distance | Planned |
| `(06)-Extract_Steps.py` | Extracts only steps and distance from the Health export | Planned |
| `(07)-Analysis.ipynb` | Cleaning, charts, tests and the optimization model | Planned |
| `(08)-Figures/` | Final charts | Planned |

## Results

*To be added when the analysis is complete.*

## Limitations

- The data describes one person, so the results cannot be generalized.
- The daily log covers a short period, so Q1, Q4 and Q5 can only show early signals.
- Some portions, prices and protein values are estimates.
- Only protein foods in the guide are counted, so actual daily protein can be higher.
- Steps are counted only when I carry my phone, and they do not capture weight training.
- The results show associations, not causes, and this is not dietary advice.

## Sources

- [USDA FoodData Central](https://fdc.nal.usda.gov/) for the protein content of basic foods
- [Compendium of Physical Activities](https://pacompendium.com/conditioning-exercise) for approximate training calories
- Product labels and online store pages, linked food by food in the ingredient guide
- Apple Health export from my own iPhone
