# Module 4: Measures of Dispersion (theory notes)

Written 8 December 2026 for B.Com 3.2 (syllabus: "Introduction, Meaning, Properties and types – Range, Quartile deviation,
Standard deviation, Co-efficient of each method"). The wording is copied or shortened from the sources named under each
heading; worked examples are shortened. Formulas use the formula notebook's symbols (σ, x̄, L, S, Q1, Q3, d, C, n, N).
ICAI writes **s** for standard deviation where the notebook writes **σ**.

Sources (saved in `sources/`):

- ICAI Foundation Paper 3, Chapter 14 Unit 2, Measures of Dispersion: `icai-foundation-p3-ch14-unit2-dispersion.pdf` (book pages 14.30–14.84)
- IGNOU ECO-07 Elements of Statistics, Unit 14 Measures of Dispersion-I: `ignou-eco07-unit14-dispersion-1.pdf` (book pages 5–20),
  https://egyankosh.ac.in/handle/123456789/13548
- IGNOU ECO-07 Elements of Statistics, Unit 15 Measures of Dispersion-II: `ignou-eco07-unit15-dispersion-2.pdf` (book pages 21–46),
  https://egyankosh.ac.in/handle/123456789/13546

Mean deviation is not in this syllabus; it appears below only where a source compares it with the other measures.

---

## 1. Introduction

Source: ICAI Foundation Paper 3, Ch. 14 Unit 2, p. 14.30; IGNOU ECO-07 Unit 14, pp. 5–6

- "The second important characteristic of a distribution is given by dispersion. Two distributions may be identical in respect
  of its first important characteristic i.e. central tendency and yet they may differ on account of scatterness." (ICAI)
- "Central tendency alone is not sufficient to analyse the data. For more meaningful analysis of the data, it is necessary to
  study dispersion i.e., the spread of the data or the extent to which items deviate from central tendency." (IGNOU)
- "To understand a set of observation, it is equally important to have knowledge of dispersion which indicates the volatility." (ICAI)
- Example (IGNOU Illustration 1): the daily sales of Firms A, B and C all average Rs. 60,000. Firm A's sales are the same every
  day, Firm B's vary a little and Firm C's vary a great deal (Rs. 18,000 to Rs. 2,10,000). "Different sets of data may have the
  same measure of central tendency, but may differ greatly in terms of spread or scatter of the items i.e. dispersion."

## 2. Meaning and definition of dispersion

Source: ICAI Foundation Paper 3, Ch. 14 Unit 2, p. 14.31; IGNOU ECO-07 Unit 14, 14.2, pp. 5–6 and 14.4, p. 6

- **Definition (ICAI):** "**Dispersion** for a given set of observations may be defined as the amount of deviation of the
  observations, usually, from an appropriate measure of central tendency."
- **Meaning (IGNOU):** "The word dispersion is used to denote the degree of heterogeneity in the data. It is an important
  characteristic indicating the extent to which observations vary among themselves. A measure of dispersion describes the
  spread or scattering of individual values around the central value."
- "Dispersion gives, on an average, by how much amount items differ from central tendency." (IGNOU p. 6)
- "A measure of dispersion is the average of the deviations of items from its mean i.e., it is an average of second order."
  (IGNOU p. 6)

## 3. Objectives (significance) of measuring dispersion

Source: IGNOU ECO-07 Unit 14, 14.3, p. 6 (points 1–4); ICAI Foundation Paper 3, Ch. 14 Unit 2, p. 14.30 (point 5)

"Measures of variations (dispersion) are calculated to serve the following purposes:"

1. **Reliability of the average:** "Measuring variability determines the reliability of an average by pointing out to what extent
   the average is representative of the entire data." (Rs. 60,000 is a perfect representative of Firm A's daily sales but
   "hardly a representative" of Firm C's Rs. 2,10,000 and Rs. 18,000.)
2. **Comparison:** "Measures of dispersion enable comparisons of two or more distributions with regard to their variability."
3. **Control of variation:** "Another purpose of measuring variability is to determine the nature and cause of variation in
   order to control the variation itself."
4. **Basis for other statistical measures:** "Measuring variability facilitates the use of other statistical measures like
   correlation, regression, statistical inference, etc."
5. **Risk:** dispersion "indicates the volatility"; "volatility measures will be useful in understanding risk involved in
   financial decision making." (ICAI)

## 4. Properties of a good (ideal) measure of dispersion

Source: IGNOU ECO-07 Unit 14, 14.4, pp. 6–7; ICAI Foundation Paper 3, Ch. 14 Unit 2, p. 14.31

ICAI in one sentence: "an ideal measure of dispersion should be properly defined, easy to comprehend, simple to compute, based
on all the observations, unaffected by sampling fluctuations and amenable to some desirable mathematical treatment."

IGNOU: a measure of dispersion is an average of second order, "hence, it should also possess all the qualities of a good
measure of an average. According to Yule and Kendall the qualities of a good measure of dispersion are as follows":

1. **Simple to understand and easy to calculate:** "Statistical measures are used even by layman. So complicated definitions
   and calculations are not desirable."
2. **Rigidly defined:** "For the same data, all the methods should produce the same answer. Different methods of computation
   leading to different answers is not proper."
3. **Based on all items:** "When it is based on all items, it will produce a more representative value."
4. **Amenable to further algebraic treatment:** "combining groups, calculations of missing values, adjustment for wrong entries,
   etc., which are possible without the knowledge of actual values of all items."
5. **Sampling stability:** "the average difference between the values obtained from the sample and the corresponding values from
   the population should be the least."
6. **Not unduly affected by extreme items:** "Extreme items, many times, are not true representatives of the data. So their
   presence should not affect the calculation to a large extent."

"This list is not a complete list of the properties of a good measure of dispersion. But these are the most important
characteristics which a good measure of dispersion should possess."

## 5. Types of measures: absolute and relative

Source: ICAI Foundation Paper 3, Ch. 14 Unit 2, pp. 14.30–14.31; IGNOU ECO-07 Unit 14, 14.5–14.6, pp. 7–8

**Absolute measures (IGNOU):** "The measures of dispersion which are expressed in terms of the original units of data are termed
as Absolute Measures." "Such measures expressed in units of data are not suitable for comparing the variability of the
distributions or series expressed in different units of measurement."

**Relative measures (IGNOU):** "obtained as ratios or percentages. Therefore, relative measures are pure numbers independent of
the unit of measurement. A measure of relative dispersion is the ratio of a measure of absolute dispersion to an appropriate
average or the selected items of the data. Hence, it is also known as Coefficient of Dispersion."
Example: a variation of 1 km in the Delhi–Bombay distance hardly matters, but 10 cm in a piece of cloth of 1.40 metres matters
a lot. "So whenever comparisons of variability in two sets of data are done, it is always done in terms of relative measures."

**The measures and their coefficients (IGNOU p. 8; ICAI p. 14.31):**

| Absolute measure | Relative measure |
| --- | --- |
| Range | Coefficient of range |
| Quartile deviation | Coefficient of quartile deviation |
| Mean deviation | Coefficient of mean deviation |
| Standard deviation | Coefficient of standard deviation (× 100 = coefficient of variation) |

IGNOU's grouping (p. 8): **based on selected items:** range ("spread for entire data") and inter-quartile range / quartile
deviation ("spread for middle 50% data"); **based on all items:** mean deviation and standard deviation; **graphic method:**
Lorenz curve. "Coefficient of standard deviation when expressed in percentages is called coefficient of variation."

**Absolute vs relative (ICAI p. 14.31 points I–III; IGNOU p. 7):**

| Basis | Absolute measures | Relative measures |
| --- | --- | --- |
| Unit | Dependent on the unit of the variable; expressed in the original units of the data | Unit free; pure numbers |
| Comparison | Not suitable for comparing series in different units | Used for comparing two or more distributions |
| Computation | Easier | "Difficult to compute and comprehend" compared with absolute measures |
| How obtained | Directly from the data (e.g. L − S) | Ratio of an absolute measure to an average or to selected items |
| Other name | — | Coefficient of dispersion |
| Examples | Range, quartile deviation, mean deviation, standard deviation | Coefficient of range, of quartile deviation, of mean deviation, coefficient of variation |

## 6. Range and coefficient of range

Source: ICAI Foundation Paper 3, Ch. 14 Unit 2, pp. 14.32–14.33 and 14.54; IGNOU ECO-07 Unit 14, 14.7, pp. 9–10

**Definition (ICAI):** "For a given set of observations, **range** may be defined as the difference between the largest and
smallest of observations."

- Range = L − S  (L = largest, S = smallest)
- Coefficient of range = (L − S) / (L + S)  (ICAI writes it × 100, as a percentage)
- IGNOU: the coefficient is "obtained by expressing range as the ratio of sum of two extreme items. In this case ratio is not
  expressed in terms of average, as the range does not depend on average. It relates only to two selected items of the data."
- **Grouped data:** "range is defined as the difference between the two extreme class boundaries" (ICAI); IGNOU: "the
  difference between the upper limit of the largest class and the lower limit of the smallest class."
- **Change of origin and scale (ICAI p. 14.32):** "Range remains unaffected due to a change of origin but affected in the same
  ratio due to a change in scale", i.e. if y = a + bx, range of y = |b| × range of x.

Examples (ICAI): wages Rs. 82, 96, 52, 75, 70, 65, 50, 70: L = 96, S = 50, range = Rs. 46, coefficient = 46/146 × 100 = 31.51.
Weights 50–54 … 70–74 kg: class boundaries 49.50 and 74.50, range = 25 kg, coefficient = 25/124 × 100 = 20.16.

**Merits of range**

1. "The range is very easy to calculate" (IGNOU p. 10); "Range is the quickest to compute" (ICAI p. 14.54).
2. "It gives us some idea about the variability of the data." (IGNOU p. 10)
3. "Range is simple and easy to understand." (IGNOU Unit 15, p. 42)
4. "The concept of range is extensively used in statistical quality control." (IGNOU p. 10; ICAI p. 14.54)
5. "Range is helpful in studying variations in the prices of shares, debentures and agricultural commodities which are very
   sensitive to price changes. The range is a good indicator for weather forecast." (IGNOU p. 10)
6. Unaffected by a change of origin. (ICAI p. 14.32)

**Demerits of range**

1. "Since range is based on only two observations, it is not regarded as an ideal measure of dispersion." (ICAI p. 14.33)
2. It is "affected too much by the presence of extreme observation(s)" (ICAI p. 14.54); "Range depends only on extreme items."
   (IGNOU Unit 15, p. 43)
3. "Since only two extreme values are used for computing range, it is a crude measure of variation." (IGNOU p. 10)
4. "Range ignores the distribution of values between the two extremes." (IGNOU Unit 14, p. 14, Check Your Progress B 6(i),
   answer "True" on p. 18)
5. Range "cannot be calculated in case of a frequency distribution with open end class intervals." (IGNOU Unit 15, p. 43)
6. Range is "not capable of mathematical treatment" and "not such a reliable and dependable measure of dispersion." (IGNOU
   Unit 15, pp. 42–43)

## 7. Quartile deviation and coefficient of quartile deviation

Source: ICAI Foundation Paper 3, Ch. 14 Unit 2, pp. 14.47–14.48 and 14.54; IGNOU ECO-07 Unit 14, 14.8, pp. 10–12

**Definition (IGNOU):** "**Quartile deviation** is defined as half the difference between the upper and lower quartiles."
ICAI calls it "quartile deviation or semi-inter-quartile range".

- QD = (Q3 − Q1) / 2
- "As the difference between Q1 and Q3 is the distance between the two quartiles, this may be called Inter Quartile Range and
  half of this, Semi-Inter Quartile Range is called Quartile Deviation." (IGNOU)
- Coefficient of QD = (Q3 − Q1) / (Q3 + Q1)  (ICAI writes it × 100). IGNOU: "This is because quartiles are also two selected
  items of the data and they have nothing to do with the average of the data."
- Quartiles (IGNOU pp. 10–12): individual and discrete series, Q1 = size of ((n + 1)/4)th item, Q3 = size of (3(n + 1)/4)th
  item; continuous series, the Q1 class is the one with N/4 observations below it, Q1 = L1 + ((N/4 − cf) / f) × C and
  Q3 = L1 + ((3N/4 − cf) / f) × C (L1 lower limit, cf cumulative frequency before the class, f its frequency, C class interval).

Example (IGNOU Illustration 3): weights of 31 workers; Q1 = 8th item = 62 kg, Q3 = 24th item = 65 kg;
QD = (65 − 62)/2 = 1.5 kg; coefficient of QD = 3/127 = 0.024.

**Merits of quartile deviation**

1. "Quartile deviation is also rigidly defined, easy to compute and not much affected by sampling fluctuations." (ICAI p. 14.54)
2. "The presence of extreme observations has no impact on quartile deviation since quartile deviation is based on the central
   fifty-percent of the observations." (ICAI p. 14.54); "It is, therefore, unaffected by extreme values." (IGNOU p. 10)
3. "Quartile deviation is the best measure of dispersion for open-end classifications" (ICAI pp. 14.48, 14.54); "it is the only
   measure of variability which can be used for open-end distribution." (IGNOU p. 10)
4. It "remains unaffected due to a change of origin". (ICAI p. 14.48)

**Demerits of quartile deviation**

1. "Quartile deviation is not based on all the observations" (ICAI p. 14.54); it "does not take into account the variability of
   the largest 25% and the smallest 25% of observations." (IGNOU p. 10)
2. "It has no desirable mathematical properties." (ICAI p. 14.54)
3. It "is affected in the same ratio due to change in scale." (ICAI p. 14.48)
4. Quartile deviation "is not such a reliable and dependable measure of dispersion." (IGNOU Unit 15, p. 43)

## 8. Standard deviation

Source: ICAI Foundation Paper 3, Ch. 14 Unit 2, pp. 14.38–14.39 and 14.42–14.43; IGNOU ECO-07 Unit 15, 15.2, pp. 21–24 and 30–32

### Definition (2 marks)

- ICAI (p. 14.38): "**Standard deviation** for a given set of observations is defined as the root mean square deviation when the
  deviations are taken from the AM of the observations."
- IGNOU (p. 22): "Standard deviation may be defined as the square root of the arithmetic mean of the squares of deviations of
  given observations from their arithmetic mean. It is usually denoted by the Greek letter σ (sigma)."
- Why squares (IGNOU pp. 21–22): mean deviation ignores signs; "a mathematical solution for ignoring signs is squaring." The root
  mean square deviation about the arithmetic mean is the least, "so it is called Standard Deviation."
- **Variance** (ICAI p. 14.39): "Sometimes the square of standard deviation, known as variance, is regarded as a measure of
  dispersion." Variance = σ².

### Steps (IGNOU p. 22)

1. Compute the arithmetic average of the series.
2. Calculate the deviations of the items from the arithmetic mean.
3. Square all the deviations.
4. Total the squared deviations and divide the sum by the number of items.
5. The square root of the result is the standard deviation.

### Formulas

- Actual mean (ICAI p. 14.38): σ = √[ Σ(x − x̄)² / n ];  grouped: σ = √[ Σf(x − x̄)² / N ]
- Without deviations (ICAI p. 14.39): σ = √[ Σx²/n − x̄² ];  grouped: σ = √[ Σfx²/N − x̄² ]
- Short-cut, assumed mean A (IGNOU p. 24): σ = √[ Σd²/n − (Σd/n)² ], d = X − A;  grouped: σ = √[ Σfd²/N − (Σfd/N)² ]
- Step deviation (IGNOU p. 24): σ = √[ Σfd'²/N − (Σfd'/N)² ] × C, d' = (X − A)/C

### Properties of standard deviation

ICAI (pp. 14.42–14.43):

1. "If all the observations assumed by a variable are constant i.e. equal, then the SD is zero." (This also holds for range
   and mean deviation.)
2. "SD remains unaffected due to a change of origin but is affected in the same ratio due to a change of scale": if
   y = a + bx, σy = |b| × σx.
3. Combined SD of two groups: σ = √[ (n1σ1² + n2σ2² + n1d1² + n2d2²) / (n1 + n2) ], where d1 = x̄1 − x̄, d2 = x̄2 − x̄ and
   x̄ = (n1x̄1 + n2x̄2)/(n1 + n2) is the combined mean.

IGNOU (pp. 30–31):

4. "For a given set of observations, standard deviation is never less than mean deviation about arithmetic mean and quartile
   deviation. In fact mean deviation is 4/5 σ and quartile deviation is 2/3 σ for normal data."
5. "Root mean square deviation calculated about a value other than arithmetic mean will always be higher than standard
   deviation."
6. In normal type data "the number of items between the range A.M. ± σ is about 68%, in the range A.M. ± 2σ is about 95% and
   in range A.M. ± 3σ almost all the items of the data lie."

### Merits of standard deviation

Source: IGNOU ECO-07 Unit 15, 15.2.4, p. 32 (points 1–4); ICAI p. 14.54 and IGNOU p. 43 (point 5)

"Among all the measures of dispersion, standard deviation is considered superior because it possesses almost all the
requisites of a good measure of dispersion."

1. "It is rigidly defined and is based on all observations of the series."
2. "It is amenable to algebraic treatment": given the number, mean and SD of several groups, "we can easily calculate the
   standard deviation of the composite group."
3. "Standard deviation is least affected by the fluctuations of sampling."
4. In a normal distribution, mean ± S.D. covers about 68% of the values (printed "68.36%") "whereas only 50% values are covered
   by quartile deviation and 57% by mean deviation. Because of this reason, standard deviation is called a 'standard measure'."
5. "Standard deviation is the most widely and commonly used measure of dispersion" (ICAI); it "is considered to be the most
   reliable and dependable measure of dispersion" (IGNOU).

### Limitations (demerits) of standard deviation

Source: IGNOU ECO-07 Unit 15, 15.2.4, p. 32; 15.6, p. 42

1. "It cannot be used for comparing the dispersion of two or more series of observations given in different units. A
   coefficient of standard deviation has to be defined for this purpose."
2. "The process of squaring deviations from mean and then taking the square-root of the mean of these squared deviations seems
   to be a complicated affair"; standard deviation "is comparatively complicated and abstract." (p. 42)
3. "Standard deviation is very much affected by the extreme values. The process of squaring deviations give undue importance to
   large deviations from arithmetic mean."
4. "The standard deviation cannot be computed for a distribution with open-end classes."

## 9. Coefficient of standard deviation and coefficient of variation

Source: IGNOU ECO-07 Unit 14, p. 8; IGNOU ECO-07 Unit 15, 15.3, pp. 32–33 and p. 43; ICAI Foundation Paper 3, Ch. 14 Unit 2, pp. 14.39, 14.45–14.46, 14.54

- Coefficient of SD = σ / x̄. "Coefficient of standard deviation when expressed in percentages is called coefficient of
  variation." (IGNOU Unit 14, p. 8)
- **Definition (ICAI p. 14.39):** "A relative measure of dispersion using standard deviation is given by **coefficient of
  variation** (cv) which is defined as the ratio of standard deviation to the corresponding arithmetic mean, expressed as a
  percentage."
- CV = (σ / x̄) × 100
- **Use (IGNOU p. 32):** "The coefficient of variation is a relative measure of dispersion and is usually expressed in the form
  of percentage. So it can be conveniently used for comparing the variability or dispersion between the two sets of the
  observations given in different units or if units are same, have wide variations in the average value. It may, thus, be used
  to measure or compare the precision of two or more sets of observations." "Whenever comparisons of variation is to be done it
  must be done in terms of coefficient of variation only."

### Which series is more consistent?

- ICAI (p. 14.46): "We would say factory A is more consistent if CVA < CVB. Otherwise factory B would be more consistent." The
  series with the larger CV is the more variable one: "As VA > VB, the wages for factory A is more variable." (p. 14.54)
- **Example (IGNOU Illustration 9, p. 33):** Team A scored 0, 1, 2, 3, 4 goals in 1, 9, 7, 5, 3 matches (25 matches); mean = 2,
  σ = √1.2 = 1.1, CV = 1.1/2 × 100 = 55%. Team B: mean 2.5 goals, σ 1.25, CV = 1.25/2.5 × 100 = 50%. "The coefficient of
  variation of Team B is less than that of Team A. So, Team B is considered to be more consistent than Team A."
- **Example (ICAI Example 14.2.16, pp. 14.45–14.46):** factory A, mean salary Rs. 4,800, SD Rs. 10: CV = 0.21; factory B, mean
  Rs. 5,000, SD Rs. 12: CV = 0.24. "Thus we conclude that factory A has more consistent structure."
- The syllabus skill activity (two batsmen) works the same way: the batsman with the smaller CV of runs is the more consistent.

## 10. Comparison of range, quartile deviation and standard deviation

Source: IGNOU ECO-07 Unit 15, 15.6, pp. 42–43

| Basis | Range | Quartile deviation | Standard deviation |
| --- | --- | --- | --- |
| Type | Spread of the data | Spread of the data | Average of the deviations from a central tendency |
| Calculation | Upper limit − lower limit | (Upper quartile − lower quartile) / 2 | Square root of the AM of the squared deviations from the AM |
| Understanding | Simple and easy to understand | To some extent understandable | Comparatively complicated and abstract |
| Items used | Not all items | Not all items | All items |
| Mathematical treatment | Not capable | Not capable | Capable |
| Extreme values | Depends only on extreme items | Not affected | Affected (more than mean deviation) |
| Open-end classes | Cannot be calculated | Can be calculated | Cannot be calculated |
| Reliability | Not reliable | Not reliable | Most reliable; least affected by sampling errors |
| Use | Limited, appropriate cases | Limited, appropriate cases | The best measure; widely used |

## 11. Formulas: sources compared with the formula notebook

- Coefficient of range and coefficient of QD: the notebook (and IGNOU) write (L − S)/(L + S) and (Q3 − Q1)/(Q3 + Q1); ICAI
  multiplies both by 100.
- Notebook page 3 writes "Q1 = (N + 1)/4" beside the continuous-series formula; IGNOU uses (n + 1)/4 for individual and discrete
  series and N/4 for continuous series (as the notebook's page 4 does).
- Standard deviation, coefficient of SD and CV: the sources agree with the notebook (ICAI writes s for σ).

## Not found in any source

- Definitions of dispersion by named authors (Bowley, Spiegel, Simpson and Kafka and others): none in the ICAI or IGNOU units.
- A ready-made numbered list of merits and demerits of range: neither source has one; the lists in section 6 are put together
  from separate sentences in ICAI and IGNOU, each marked.
- Separate theory on the coefficient of standard deviation beyond "σ / x̄, and × 100 is the coefficient of variation".
- A worked example on two batsmen: the sources use football teams (IGNOU) and factories (ICAI).
