"""Report text for module_summary (shared by the Word and PDF renderers)."""

# ---------- Overview ----------
P("Overview", "h1")
P("This report analyses whether hotel bookings are cancelled more often at a city hotel than at a resort hotel. "
  "Cancellations are expensive for hotels because rooms held for guests who never arrive often cannot be resold, so "
  "knowing which bookings are most at risk is a basic input for pricing and overbooking decisions. The analysis uses "
  "the <i>Hotel Booking Demand</i> dataset (Antonio et al., 2019), downloaded as a CSV file from the TidyTuesday "
  "project: https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-02-11. It continues Project 1, "
  "which studied hotel <i>searches</i>, by looking at what happens after a booking is made.")

# ---------- Dataset Description ----------
P("Dataset Description", "h1")
P("The dataset contains real bookings from two hotels in Portugal, a resort hotel in the Algarve and a city hotel in "
  "Lisbon, for guests due to arrive between 1 July 2015 and 31 August 2017. It was extracted from the hotels' "
  "property management systems, and all data that could identify the hotels or their guests was removed before "
  "publication (Antonio et al., 2019). The CSV file has 119,390 rows (one per booking) and 32 columns: the 31 original "
  "variables plus a <font face='Courier'>hotel</font> column that labels each row as City Hotel (79,330 bookings) or "
  "Resort Hotel (40,060 bookings). The two key variables are <font face='Courier'>hotel</font> (the grouping "
  "variable) and <font face='Courier'>is_canceled</font> (1 if the booking was cancelled, 0 if not). Supporting "
  "variables include <font face='Courier'>lead_time</font> (days between booking and arrival), "
  "<font face='Courier'>adr</font> (average daily rate, the price per night), "
  "<font face='Courier'>arrival_date_month</font> and <font face='Courier'>deposit_type</font>.")

# ---------- Methods ----------
P("Methods", "h1")
P("Initial data screening.", "h2")
P("Before describing the data or testing anything, the notebook screened it for missing values, duplicate rows and "
  "impossible values, and recorded each decision in writing. This follows the <i>initial data analysis</i> (IDA) "
  "framework of Lusa et al. (2024), who argue that data properties should be checked in a structured, documented "
  "step that comes before, and stays separate from, the analysis of the research question, because undocumented "
  "decisions made along the way weaken reproducibility. Following that framework, the screening section did not look at the "
  "relationship between hotel and cancellation. Missing values in <font face='Courier'>agent</font> and "
  "<font face='Courier'>company</font> were treated as <i>not applicable</i> rather than lost data, because the "
  "dataset authors define them that way (Antonio et al., 2019). No rows were removed. Instead, two data quirks found "
  "in screening were carried forward as planned sensitivity checks.")
P("Descriptive statistics.", "h2")
P("Summary statistics (<font face='Courier'>df.describe</font>), category counts and skewness values were computed "
  "for the main variables, overall and per hotel. Lusa et al. (2024) list univariate descriptions that look for "
  "unexpected values and sparse categories as a core part of IDA, and that guided this step. Because lead time, "
  "price and length of stay turned out to be strongly right-skewed, medians were reported alongside means as the "
  "typical value.")
P("Visual models.", "h2")
P("Four figures were made, each for a different part of the question. A bar chart with 95% confidence intervals "
  "shows the two cancellation rates being compared. Histograms show how lead time is distributed for cancelled and "
  "kept bookings. A line chart by arrival month checks whether the hotel difference holds across the year. A "
  "boxplot compares prices, because boxplots summarise skewed data with medians and quartiles instead of being "
  "pulled by extreme values.")
P("Hypothesis test.", "h2")
P("Both variables in the question are categorical, so the data forms a 2 × 2 contingency table of hotel by "
  "cancellation status. The chi-square test of independence is designed for exactly this case: it compares the "
  "observed counts with the counts expected if the two variables were independent (SciPy Developers, n.d.). The "
  "hypotheses were H<sub>0</sub>: cancellation status is independent of hotel type, and H<sub>1</sub>: cancellation "
  "status depends on hotel type, tested two-sided at α = 0.05. The test assumes that each booking is counted once, "
  "that observations are independent, and that every expected cell count is at least 5 (SciPy Developers, n.d.). "
  "The smallest expected count was 14,839, so the last assumption is easily met. SciPy applies Yates' continuity "
  "correction to 2 × 2 tables by default (SciPy Developers, n.d.), and that default was kept.")
P("With a sample this large, a significance test will flag almost any difference, however small, so a p-value on "
  "its own says little about how much a difference matters, and effect sizes should be reported with it (Sullivan "
  "&amp; Feinn, 2012). The notebook therefore also reports the difference in cancellation rates with a 95% "
  "confidence interval, the relative risk, the odds ratio and Cramér's V. It also re-runs the test (a) without exact "
  "duplicate rows and (b) on <i>No Deposit</i> bookings only, the two sensitivity checks planned during screening.")

# ---------- Results ----------
P("Results", "h1")
P("<b>Descriptive statistics.</b> Overall, 37.0% of bookings were cancelled. Lead time has a median of 69 days and a "
  "mean of 104 days, and its long right tail reaches 737 days (skewness 1.35). The median price per night is 94.6, "
  "and the distribution has one extreme value of 5,400 (skewness 10.5). The city hotel has higher median prices "
  "(99.9 vs. 75.0) and longer median lead times (74 vs. 57 days). Screening found that 26.8% of rows are exact "
  "duplicates of another row, and that 99.4% of <i>Non Refund</i> bookings were cancelled, compared with 28.4% of "
  "<i>No Deposit</i> bookings. Non Refund bookings make up 16.2% of city-hotel bookings but only 4.3% at the "
  "resort.")
P("<b>Visual models.</b> Figure 1 shows the central result: 41.7% of city-hotel bookings were cancelled compared with "
  "27.8% at the resort, and the 95% confidence intervals are narrow and far apart. Figure 2 (in the notebook) shows that "
  "at both hotels, cancelled bookings were made much further ahead (median lead time 115 and 109 days) than kept "
  "bookings (50 and 38 days). Figure 3 shows the city hotel's cancellation rate above the resort's in all 12 arrival "
  "months, while the resort's rate rises in summer and falls in winter. Figure 4 (in the notebook) shows that price "
  "is not a consistent driver: at the city hotel, cancelled and kept bookings have nearly identical median prices, "
  "while at the resort cancelled bookings were somewhat more expensive (median 84 vs. 72). Of the four, Figure 1 "
  "answers the question most directly, and Figure 3 supports it best, because it shows the gap is not seasonal.")
figure("fig1_cancellation_rate_by_hotel.png", 1, "Share of Bookings Cancelled, by Hotel (95% Confidence Intervals)", 4.2)
figure("fig3_cancellation_rate_by_month.png", 3, "Share of Bookings Cancelled, by Arrival Month and Hotel", 5.2)

P("<b>Hypothesis test.</b> The chi-square test rejected the null hypothesis: χ²(1, N = 119,390) = 2,224.92, "
  "p &lt; .001. The p-value is too small to display; it is effectively zero. The city hotel's cancellation rate was "
  "14.0 percentage points higher (95% CI [13.4, 14.5]), a relative risk of 1.50 and an odds ratio of 1.86 "
  "(95% CI [1.82, 1.91]). Cramér's V was 0.137, so the association is clearly real but weak to moderate in size.")

table(1, "Chi-Square Test of Hotel by Cancellation Status, Main Test and Sensitivity Checks", [
    ["Subset", "N", "City rate", "Resort rate", "χ²", "p", "Cramér's V"],
    ["All bookings (main test)", "119,390", "41.7%", "27.8%", "2,224.9", "< .001", "0.137"],
    ["Exact duplicates removed", "87,396", "30.0%", "23.5%", "447.7", "< .001", "0.072"],
    ["No Deposit bookings only", "104,641", "30.5%", "24.7%", "391.5", "< .001", "0.061"],
], "From analysis.ipynb, Section 6. All tests have 1 degree of freedom.")
P("Table 1 shows that the conclusion holds in both sensitivity checks: the city hotel's rate is still higher and "
  "p stays far below .05. However, the size of the effect shrinks by about half when duplicates are removed "
  "(V = 0.072), and by a similar amount when only bookings without a deposit are compared (V = 0.061).")

# ---------- Non-technical ----------
P("Interpretation for a Non-Technical Audience", "h1")
P("Out of every ten bookings at the Lisbon city hotel, about four were cancelled. At the Algarve resort hotel it was "
  "closer to three. The statistical test asks whether a gap this large could easily appear by chance if the two "
  "hotels actually had the same cancellation rate. With almost 120,000 bookings, the answer is clearly no: the gap is "
  "real, and it shows up in every month of the year, not just in one busy season.")
P("Two cautions matter for anyone acting on this. First, \"real\" does not mean \"large\". When obviously repeated "
  "booking records and a special type of non-refundable booking are set aside, the gap becomes smaller: about 30% "
  "versus 24% instead of 42% versus 28%. Second, this analysis shows that the hotels differ. It does not show "
  "<i>why</i>. City-hotel guests tend to book further ahead, and bookings made far ahead are cancelled much more "
  "often at both hotels, so the type of guest may matter more than the hotel itself. For a hotel manager, the "
  "practical lesson is that the city hotel should expect more cancellations, and that bookings made many months in "
  "advance are the ones to watch most closely.")

# ---------- Limitations ----------
P("Limitations and Potential Bias", "h1")
P("<b>Limited and specific sample.</b> The data comes from only two hotels in one country over about two years, so "
  "\"city hotel\" and \"resort hotel\" here mean these two particular properties. The dataset authors describe the "
  "data as specific to these hotels (Antonio et al., 2019). The results cannot be generalised to city and resort "
  "hotels in general, and the two years are pooled, so changes over time are hidden.")
P("<b>Duplicate rows and independence.</b> Because all identifying fields were removed for privacy (Antonio et al., "
  "2019), the data has no booking ID, and 26.8% of rows are exact copies of another row. Some are probably separate "
  "rooms in one group booking, which would usually be cancelled together. The chi-square test assumes independent "
  "observations (SciPy Developers, n.d.), so group bookings make the main test overstate how much evidence there is, "
  "and they inflate the effect size, as the sensitivity check shows.")
P("<b>Confounding and interpretation bias.</b> The two hotels differ in more than location. The city hotel has many "
  "more Non Refund bookings, which were almost always cancelled, and longer lead times, which go with more "
  "cancellations. A simple two-group test cannot separate these factors, so reading the result as \"city hotels "
  "cause cancellations\" would be a confounding error. A further risk is interpretation bias from the sample size "
  "itself: with N = 119,390 the p-value is almost guaranteed to be tiny, so focusing on it would make a modest "
  "difference look more important than it is (Sullivan &amp; Feinn, 2012). Reporting effect sizes and sensitivity "
  "checks was meant to limit this. Finally, the meaning of some fields is uncertain. The 99.4% cancellation rate "
  "for Non Refund bookings suggests this label does not mean what its name says, and the currency of the price "
  "variable is not stated.")
P("<b>Next steps.</b> A logistic regression with hotel, lead time, deposit type and market segment as predictors "
  "would estimate the hotel effect while holding the other factors constant, and analysing each year separately "
  "would show whether the gap is stable over time.")

# ---------- References ----------
page_break()
P("References", "h1")
for r in [
    "Antonio, N., de Almeida, A., &amp; Nunes, L. (2019). Hotel booking demand datasets. <i>Data in Brief, 22</i>, "
    "41–49. https://doi.org/10.1016/j.dib.2018.11.126",
    "Lusa, L., Proust-Lima, C., Schmidt, C. O., Lee, K. J., le Cessie, S., Baillie, M., Lawrence, F., &amp; "
    "Huebner, M. (2024). Initial data analysis for longitudinal studies to build a solid foundation for reproducible "
    "analysis. <i>PLOS ONE, 19</i>(5), Article e0295726. https://doi.org/10.1371/journal.pone.0295726",
    "SciPy Developers. (n.d.). <i>scipy.stats.chi2_contingency</i> (Version 1.18) [Computer software documentation]. "
    "https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html",
    "Sullivan, G. M., &amp; Feinn, R. (2012). Using effect size—or why the P value is not enough. <i>Journal of "
    "Graduate Medical Education, 4</i>(3), 279–282. https://doi.org/10.4300/JGME-D-12-00156.1",
]:
    P(r, "ref")
