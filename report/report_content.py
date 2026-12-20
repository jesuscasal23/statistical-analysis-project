"""Report text for module_summary (shared by the Word and PDF renderers)."""

C = lambda name: f"<font face='Courier'>{name}</font>"  # variable names in monospace

# ---------- Overview ----------
P("Overview", "h1")
P("This report looks at a simple question: are hotel bookings cancelled more often at a city hotel than at a resort "
  "hotel? Cancellations matter to hotels, because a room held for a guest who never arrives may end up standing "
  "empty. The analysis uses the <i>Hotel Booking Demand</i> dataset (Antonio et al., 2019), downloaded as a CSV file "
  "from the TidyTuesday project: https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-02-11. "
  "It follows on from Project 1, which looked at hotel <i>searches</i>, and this time looks at what happens after a "
  "booking has been made.")

# ---------- Dataset Description ----------
P("Dataset Description", "h1")
P("The dataset holds real bookings from two hotels in Portugal: a resort hotel in the Algarve and a city hotel in "
  "Lisbon. The bookings are for guests due to arrive between 1 July 2015 and 31 August 2017, and they were taken "
  "from the hotels' booking systems with everything that could identify the hotels or their guests removed "
  f"(Antonio et al., 2019). The CSV file has 119,390 rows, one per booking, and 32 columns. These are the 31 original "
  f"variables plus a {C('hotel')} column, which marks each booking as City Hotel (79,330 bookings) or Resort Hotel "
  f"(40,060 bookings). The two key variables are {C('hotel')}, the grouping variable, and {C('is_canceled')}, which "
  f"is 1 if the booking was cancelled and 0 if not. Other variables used along the way are {C('lead_time')} (the "
  f"days between booking and arrival), {C('adr')} (the average daily rate, or price per night), "
  f"{C('arrival_date_month')} and {C('deposit_type')}.")

# ---------- Methods ----------
P("Methods", "h1")
P("Initial data screening", "h2")
P("Before describing the data or testing anything, I checked it for problems: missing values, duplicate rows and "
  "values that cannot be right. Each decision was written down in the notebook. This follows the <i>initial data "
  "analysis</i> (IDA) framework of Lusa et al. (2024). They argue that the properties of the data should be checked "
  "in a structured, documented step. That step should come before the research question is analysed, and stay "
  "separate from it, because decisions made on the fly make an analysis harder to reproduce.")
P("The screening was done before looking at whether cancellation depends on the hotel, and it found three "
  "oddities in the data. The first is by design. The columns " + C('agent') + " and " + C('company') + ", which "
  "record the travel agency or company that made a booking, are often empty (14% and 94% of rows). This does not "
  "mean information was lost: an empty value means the booking was not made through an agent or a company (Antonio "
  "et al., 2019). So nothing had to be fixed. The other two oddities have no known cause. The second is that 26.8% "
  "of rows are exact copies of another row. The third is that 99.4% of <i>Non Refund</i> bookings were cancelled, "
  "which is odd for bookings that cannot be refunded. Instead of guessing and deleting rows, I kept all rows and "
  "planned two extra checks: the hypothesis test is run again without the duplicates, and again on <i>No "
  "Deposit</i> bookings only (see Hypothesis Test).")
P("Descriptive statistics", "h2")
P(f"I computed summary statistics ({C('df.describe')}), category counts and skewness values for the main variables. "
  "I also compared the medians of the key variables between the two hotels. Lusa et al. (2024) list univariate descriptions as a core part of IDA. These "
  "look at one variable at a time and watch for unexpected values and very small categories. Lead time, price and "
  "length of stay all turned out to be strongly right-skewed. For that reason I report medians next to means as "
  "the typical value. Five figures support this step: four with the category shares (Figures 1 to 4) and one "
  "with the distributions of lead time and price (Figure 5).")
P("Visual models", "h2")
P("Four figures address the main question, and each one answers a smaller question of its own. First, are "
  "bookings really cancelled more often at the city hotel? A bar chart with 95% confidence intervals shows the two "
  "cancellation rates side by side (Figure 6). Second, are cancelled bookings made further ahead than kept ones? "
  "Histograms show how lead time is spread out in both groups (Figure 7). Third, is the difference between the "
  "hotels the same across the whole year, or does it only appear in some seasons? A line chart by arrival month "
  "answers this (Figure 8). Fourth, does price explain who cancels? A boxplot compares the prices of cancelled and "
  "kept bookings (Figure 9). A boxplot suits skewed data because it shows medians and quartiles, which extreme "
  "values do not pull around.")
P("Hypothesis test", "h2")
P("Both variables in the question are categorical, so together they form a 2 × 2 table of counts: hotel by "
  "cancellation status. The chi-square test of independence is made for exactly this case. It compares the counts "
  "we observed with the counts we would expect if the two variables were unrelated (SciPy Developers, n.d.).")
P("The null hypothesis, H<sub>0</sub>, was that cancellation status is independent of hotel type. The alternative, "
  "H<sub>1</sub>, was that cancellation status depends on hotel type. The test was two-sided, at α = .05. It rests on "
  "three assumptions: each booking is counted once, the bookings are independent of each other, and every expected "
  "cell count is at least 5 (McHugh, 2013). The smallest expected count was 14,839, so the last assumption "
  "is easily met. For 2 × 2 tables, SciPy applies Yates' continuity correction by default (SciPy Developers, n.d.). "
  "I kept that default.")
P("There is one catch with a sample this large. A significance test will flag almost any difference, however small. "
  "So a p-value on its own says little about how much a difference matters, and effect sizes should be reported "
  "alongside it (Sullivan &amp; Feinn, 2012). The notebook therefore also reports the difference in cancellation "
  "rates with a 95% confidence interval, the relative risk, the odds ratio and Cramér's <i>V</i>. It also re-runs "
  "the test twice: once without exact duplicate rows, and once on <i>No Deposit</i> bookings only. These are the two "
  "sensitivity checks planned during screening. Three more figures explain the test visually.")

# ---------- Results ----------
P("Results", "h1")
P("Descriptive statistics", "h2")
figure("fig1_hotel_shares.png", 1, "Share of Bookings by Hotel", 5.5, "4")
P("Overall, 37.0% of bookings were cancelled, so cancelling is common rather than rare. Figure 1 shows how the "
  "bookings are split between the two hotels. Two thirds (66.4%) are for the city hotel and one third (33.6%) for "
  "the resort. So the city hotel's cancellation rate rests on about twice as many bookings as the resort's.")
figure("fig2_customer_type_shares.png", 2, "Share of Bookings by Customer Type", 5.5, "4")
P("Figure 2 shows the customer types. Three in four bookings (75.1%) are <i>Transient</i>, which means individual "
  "bookings. <i>Transient-Party</i> bookings make up 21.0%, while <i>Contract</i> (3.4%) and <i>Group</i> (0.5%) "
  "bookings are rare.")
figure("fig3_deposit_type_shares.png", 3, "Share of Bookings by Deposit Type", 5.5, "4")
P("Figure 3 shows the deposit types. Almost nine in ten bookings (87.6%) needed no deposit, and 12.2% were "
  "<i>Non Refund</i>. <i>Refundable</i> deposits are almost absent, with only 162 bookings (0.1%). The Non Refund "
  "group is small, but it matters later, because almost all of these bookings were cancelled.")
figure("fig4_market_segment_shares.png", 4, "Share of Bookings by Market Segment", 5.5, "4")
P("Figure 4 shows the market segments, and how uneven some categories are. Online travel agents bring in 47.3% of "
  "all bookings, followed by offline travel agents and tour operators (20.3%) and groups (16.6%). Segments such as "
  "<i>Aviation</i> (237 bookings) and <i>Undefined</i> (2 bookings) barely appear.")
figure("fig5_numeric_distributions.png", 5, "Distributions of Lead Time and Price per Night", 6.0, "4")
P("Figure 5 shows the shape of the two main numeric variables. Lead time has a median of 69 days, but a mean of 104 "
  "days. The mean is higher because a few bookings are made very far ahead, up to 737 days (skewness 1.35). Price "
  "per night has a median of 94.6. It also has one extreme value of 5,400 (skewness 10.5). In both panels the mean "
  "sits to the right of the median, which is what a long right tail does. The price panel shows prices from 0 to 400 "
  "per night. That range covers 119,381 of the 119,390 bookings, so only nine are left out of the plot, including the "
  "extreme value. The median and mean lines still use all bookings.")
P("The two hotels also differ in ways that matter later. The city hotel is more expensive (median 99.9 vs. 75.0) "
  "and its guests book further ahead (median 74 vs. 57 days). Screening found two surprises. First, 26.8% of rows "
  "are exact copies of another row. Second, 99.4% of <i>Non Refund</i> bookings were cancelled, compared with 28.4% "
  "of <i>No Deposit</i> bookings. Non Refund bookings make up 16.2% of city-hotel bookings, but only 4.3% at the "
  "resort. In the same way, 95.4% of resort bookings needed no deposit, against 83.8% at the city hotel.")

P("Visual models", "h2")
figure("fig6_cancellation_rate_by_hotel.png", 6, "Share of Bookings Cancelled, by Hotel (95% Confidence Intervals)", 4.2)
P("Figure 6 shows the central result. At the city hotel, 41.7% of bookings were cancelled. At the resort it was "
  "27.8%. The 95% confidence intervals are narrow and far apart.")
figure("fig7_lead_time_by_status.png", 7, "Lead Time Distribution of Cancelled and Kept Bookings, by Hotel", 6.0)
P("Figure 7 shows that at both hotels, cancelled bookings were made much further ahead. Their median lead time was "
  "115 days at the city hotel and 109 days at the resort. For kept bookings it was 50 and 38 days.")
figure("fig8_cancellation_rate_by_month.png", 8, "Share of Bookings Cancelled, by Arrival Month and Hotel", 5.6)
P("Figure 8 shows the city hotel's cancellation rate above the resort's in all 12 arrival months. The resort's rate "
  "goes up in summer and down in winter, but it never catches up. The city hotel's rate stays between about 37% and "
  "46% all year. The resort's rate is highest from June to September (31% to 33%) and lowest in January and November "
  "(under 19%). So the gap is widest in January, 39.7% against 14.8%, and narrowest in August, 40.1% against 33.4%.")
figure("fig9_adr_by_hotel_status.png", 9, "Price per Night by Hotel and Booking Status", 4.8)
P("Figure 9 shows that price does not explain much. At the city hotel, cancelled and kept bookings have almost the "
  "same median price: 99.75 for cancelled and 99.9 for kept bookings. At the resort, cancelled bookings were somewhat "
  "more expensive (median 84 vs. 72). The single price of 5,400 is left out of this plot only, so that the boxes stay "
  "readable.")
P("So the four questions have clear answers. First, bookings are cancelled clearly more often at the city hotel "
  "(Figure 6). Second, at both hotels, cancelled bookings were made much further ahead than kept ones (Figure 7). "
  "Third, the difference is not a seasonal effect, because the city hotel's rate is higher in all 12 months "
  "(Figure 8). Fourth, price explains little (Figure 9), so lead time is much more clearly linked to cancelling than "
  "price is. Figure 6 answers the main question most directly, and Figure 8 supports it best.")

P("Hypothesis test", "h2")
figure("fig10_observed_vs_expected.png", 10, "Observed and Expected Bookings in Each Cell of the 2 × 2 Table", 5.4, "6")
P("Figure 10 shows what the chi-square test compares. If the hotel made no difference, we would expect about 29,385 "
  "cancellations at the city hotel. We observed 33,102, which is about 3,700 more. The resort had about 3,700 fewer "
  "than expected. The test statistic is built from these gaps.")
figure("fig11_null_distributions.png", 11, "The Observed Test Statistics Compared With Their Distributions Under H<sub>0</sub>", 6.2, "6")
P("The chi-square test rejected the null hypothesis: χ²(1, <i>N</i> = 119,390) = 2,224.92, <i>p</i> &lt; .001. The "
  "p-value is too small for the computer to display, so it is effectively zero. Figure 11 shows why. If H<sub>0</sub> "
  "were true, a chi-square value above 3.84 would happen only 5% of the time. Our value is about 579 times as large. "
  "Written as a <i>z</i>-test on the familiar bell curve, the observed difference sits 47 standard errors away from "
  "zero, far beyond the cut-off of 1.96.")
P("The size of the effect is a separate question. The city hotel's cancellation rate was 14.0 percentage points "
  "higher (95% CI [13.4, 14.5]). That is a relative risk of 1.50 and an odds ratio of 1.86 (95% CI [1.82, 1.91]). "
  "Cramér's <i>V</i> was 0.137. So the link is clearly real, but small.")
table(1, "Chi-Square Test of Hotel by Cancellation Status, Main Test and Sensitivity Checks", [
    ["Subset", "N", "City rate", "Resort rate", "χ²", "p", "Cramér's V"],
    ["All bookings (main test)", "119,390", "41.7%", "27.8%", "2,224.9", "< .001", "0.137"],
    ["Exact duplicates removed", "87,396", "30.0%", "23.5%", "447.7", "< .001", "0.072"],
    ["No Deposit bookings only", "104,641", "30.5%", "24.7%", "391.5", "< .001", "0.061"],
], "From analysis.ipynb, Section 6. All tests have 1 degree of freedom.")
figure("fig12_sensitivity_effect_sizes.png", 12, "Difference in Cancellation Rate (City Minus Resort) in the Main Test and Sensitivity Checks", 5.4, "6")
P("Table 1 and Figure 12 show the two sensitivity checks. In both, the city hotel's rate is still higher, and "
  "<i>p</i> stays far below .05. But the gap shrinks. It falls from 14.0 percentage points to 6.6 when duplicates "
  "are removed, and to 5.7 when only bookings without a deposit are compared. Cramér's <i>V</i> roughly halves too, "
  "to 0.072 and 0.061.")

# ---------- Non-technical ----------
P("Interpretation for a Non-Technical Audience", "h1")
P("Out of every ten bookings at the Lisbon city hotel, about four were cancelled. At the Algarve resort hotel, it was "
  "closer to three. The statistical test asks a simple question. Could a gap this big appear just by chance, if both "
  "hotels really had the same cancellation rate? With almost 120,000 bookings, the answer is clearly no. The gap is "
  "real. It also shows up in every month of the year, not just in one busy season.")
P("There are two things to keep in mind before acting on this. First, \"real\" does not mean \"large\". Some booking "
  "records appear several times, and one special type of non-refundable booking behaves very oddly. When either of "
  "these is set aside, the gap gets smaller: about 30% against 24%, instead of 42% against 28%.")
P("Second, this analysis shows <i>that</i> the hotels differ. It does not show <i>why</i>. City-hotel guests tend to "
  "book further ahead, and bookings made far ahead are cancelled much more often at both hotels. So the type of "
  "guest may matter more than the hotel itself. For a hotel manager, the practical lesson is this: expect more "
  "cancellations at the city hotel, and keep a close eye on bookings made many months in advance.")

# ---------- Limitations ----------
P("Limitations and Potential Bias", "h1")
P("Limited and specific sample", "h2")
P("The data comes from only two hotels, in one country, over about two years. So \"city hotel\" and \"resort hotel\" "
  "here mean these two particular hotels. The dataset authors describe the data as specific to these hotels "
  "(Antonio et al., 2019). The results cannot be generalised to city and resort hotels in general. Also, the two "
  "years are pooled together, so any change over time is hidden.")
P("Duplicate rows and independence", "h2")
P("Everything that could identify a booking was removed for privacy (Antonio et al., 2019). As a result, the data "
  "has no booking ID, and 26.8% of rows are exact copies of another row. Some of these are probably separate rooms "
  "in one group booking. Rooms in a group booking are usually cancelled together. The chi-square test assumes that "
  "observations are independent (McHugh, 2013). Group bookings break that assumption. They make the main "
  "test look like stronger evidence than it really is, and they inflate the effect size, as the sensitivity check "
  "shows.")
P("Confounding and interpretation bias", "h2")
P("The two hotels differ in more than their location. The city hotel has many more Non Refund bookings, which were "
  "almost always cancelled. Its guests also book further ahead, and early bookings get cancelled more often. A "
  "simple two-group test cannot separate these factors. Reading the result as \"city hotels cause cancellations\" "
  "would therefore be a confounding error.")
P("The sample size itself is another source of bias in how results are read. With <i>N</i> = 119,390, the p-value "
  "is almost guaranteed to be tiny. Focusing on it would make a modest difference look more important than it is "
  "(Sullivan &amp; Feinn, 2012). Reporting effect sizes and sensitivity checks was meant to guard against this. "
  "Finally, the meaning of some fields is uncertain. A 99.4% cancellation rate for Non Refund bookings suggests "
  "that this label does not mean what its name says. The currency of the price variable is not stated either.")
P("What worked and what did not", "h2")
P("Doing the screening first worked well. It found the duplicate rows and the odd Non Refund pattern before I ran "
  "the test. So the two sensitivity checks were planned in advance, not added after I had seen the result. Reporting "
  "effect sizes next to the p-value also worked. Figure 12 gives a much more honest picture of the hotel gap than "
  "the p-value alone.")
P("Some things did not work as well. The chi-square test answers only one question: is there a difference? It "
  "cannot say why the difference exists. With this sample size, the p-value was also no help in judging how "
  "important the difference is. Finally, the data alone could not settle what the duplicates and the Non Refund "
  "label really mean, because there are no booking IDs to trace them back. These questions stay open.")
P("Next steps", "h2")
P("A logistic regression could estimate the hotel effect while holding the other factors constant. Its predictors "
  "would be hotel, lead time, deposit type and market segment. Analysing each year separately would also show "
  "whether the gap stays stable over time.")

# ---------- References ----------
page_break()
P("References", "h1")
for r in [
    "Antonio, N., de Almeida, A., &amp; Nunes, L. (2019). Hotel booking demand datasets. <i>Data in Brief, 22</i>, "
    "41–49. https://doi.org/10.1016/j.dib.2018.11.126",
    "Lusa, L., Proust-Lima, C., Schmidt, C. O., Lee, K. J., le Cessie, S., Baillie, M., Lawrence, F., &amp; "
    "Huebner, M. (2024). Initial data analysis for longitudinal studies to build a solid foundation for reproducible "
    "analysis. <i>PLOS ONE, 19</i>(5), Article e0295726. https://doi.org/10.1371/journal.pone.0295726",
    "McHugh, M. L. (2013). The chi-square test of independence. <i>Biochemia Medica, 23</i>(2), 143–149. "
    "https://doi.org/10.11613/BM.2013.018",
    "SciPy Developers. (n.d.). <i>scipy.stats.chi2_contingency</i> (Version 1.18) [Computer software documentation]. "
    "https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html",
    "Sullivan, G. M., &amp; Feinn, R. (2012). Using effect size—or why the P value is not enough. <i>Journal of "
    "Graduate Medical Education, 4</i>(3), 279–282. https://doi.org/10.4300/JGME-D-12-00156.1",
]:
    P(r, "ref")
