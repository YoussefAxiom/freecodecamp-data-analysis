# freeCodeCamp — Data Analysis with Python (certification record)

The record for the freeCodeCamp **Data Analysis with Python** certification: the five required projects, each in its own repository with its code, its run output and its tests (four of the five also ship a notebook; the sea-level predictor is a plain module), plus what the certification actually requires.

## The five projects

| # | project | repository | what it does |
| --- | --- | --- | --- |
| 1 | Mean-Variance-Standard Deviation Calculator | [repo](https://github.com/YoussefAxiom/mean-variance-stddev-calculator) | mean, variance, standard deviation, max, min and sum of a 3x3 matrix |
| 2 | Demographic Data Analyzer | [repo](https://github.com/YoussefAxiom/demographic-data-analyzer) | answers questions about the 1994 census extract with pandas |
| 3 | Medical Data Visualizer | [repo](https://github.com/YoussefAxiom/medical-data-visualizer) | categorical plot and correlation heat map of the examination data |
| 4 | Page View Time Series Visualizer | [repo](https://github.com/YoussefAxiom/page-view-time-series-visualizer) | line, bar and box plots of forum page views, 2016-2019 |
| 5 | Sea Level Predictor | [repo](https://github.com/YoussefAxiom/sea-level-predictor) | two regression lines on the CSIRO series and the 2050 prediction |

All five exist as separate repositories. Each one is a project you can open, run and check, not a screenshot.

## What the certification requires

freeCodeCamp issues the certification on the account page once the five projects are submitted there and pass its own tests. That submission is an action on the freeCodeCamp account, not something a repository can do, and this record does not claim it has happened.

| item | state |
| --- | --- |
| Five projects built and pushed | done — the table above |
| Projects submitted on freeCodeCamp | **not recorded here** |
| Certificate issued | **not recorded here** — the certificate URL goes here once freeCodeCamp issues it |

## Status and mastery

See [STATUS.md](STATUS.md).

## Interview question

**You have five small pandas projects. What did they actually teach that a single big project would not?**

That each pandas operation has a shape you can check: a group-by returns one row per key, a merge can change the row count, a correlation matrix is symmetric with ones on the diagonal. Five small projects each forced one of those checks in isolation, so a wrong result is obvious instead of hidden inside a large pipeline.

---

# freeCodeCamp — تحليل البيانات ببايثون (سجل الشهادة)

سجل شهادة freeCodeCamp في **Data Analysis with Python**: المشاريع الخمسة المطلوبة، كل واحد في ريبو مستقل بنوتبوكه ومخرجات تشغيله واختباراته، ومعاه اللي الشهادة بتطلبه فعلًا.

| # | المشروع | الريبو |
| --- | --- | --- |
| ١ | حاسبة المتوسط والتباين والانحراف المعياري | [الريبو](https://github.com/YoussefAxiom/mean-variance-stddev-calculator) |
| ٢ | محلّل البيانات الديموغرافية | [الريبو](https://github.com/YoussefAxiom/demographic-data-analyzer) |
| ٣ | مصوّر البيانات الطبية | [الريبو](https://github.com/YoussefAxiom/medical-data-visualizer) |
| ٤ | مصوّر مشاهدات الصفحات الزمنية | [الريبو](https://github.com/YoussefAxiom/page-view-time-series-visualizer) |
| ٥ | متنبئ منسوب البحر | [الريبو](https://github.com/YoussefAxiom/sea-level-predictor) |

**اللي الشهادة بتطلبه:** freeCodeCamp بتصدر الشهادة من صفحة الحساب بعد رفع المشاريع الخمسة هناك ونجاح اختباراتهم. الرفع ده إجراء على حساب freeCodeCamp نفسه، مش حاجة ريبو يقدر يعملها، والسجل ده مابيدّعيش إنه حصل.

## The analysis project

`analysis/pageviews.py` is a complete small analysis on real data: 1,304 days of forum page views, cleaned to 1,238 by dropping the top and bottom 2.5%, described, plotted twice, and closed with two conclusions.

```bash
pip install -r requirements.txt
cd analysis && python3 pageviews.py        # prints the numbers, writes trend.png and distribution.png
python3 -m unittest analysis/test_analysis.py -v   # 6 tests
```

Real output:

```
read 1304 days, 1238 survive the percentile filter
  days       1238
  mean       63060.15
  median     57197.5
  std        31674.63
  min        18060
  max        177588
  first_day  2016-05-19
  last_day   2019-12-03
wrote trend.png and distribution.png

conclusions:
  - The series is right-skewed: mean 63060 against median 57198, so a typical day is below
    the average and a handful of big days pull it up.
  - Growth is real but uneven: the last twelve months average 107034 views a day against
    29814 in the first twelve, +259%.
```

![Monthly average](analysis/trend.png)

![Distribution](analysis/distribution.png)

Both plots were inspected by eye: the monthly line rises from about 20,000 to about 150,000 views a day, and the histogram is a single right-skewed hump with no second peak.

## Interview question: `groupby().agg()` or `pivot_table()`?

They compute the same aggregations; they differ in the shape you want back. `groupby("month")["views"].mean()` gives a Series indexed by month, which is what you plot. `pivot_table(index="month", columns="year", values="views", aggfunc="mean")` gives a table with a row per month and a column per year, which is what you compare or hand to a heat map. Here the monthly trend uses the first shape and the year-by-month comparison would use the second; the mistake is to reshape with `pivot_table` and then flatten it again just to draw a line.
