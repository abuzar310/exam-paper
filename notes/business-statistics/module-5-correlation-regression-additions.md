# Module 5: Correlation and Regression (additions to the chapter notes)

Written 8 December 2026. `correlation.md` (Ch. 7) and `regression-theory.md` (Ch. 8) are the class chapter notes; this file adds
only what they lack or cover thinly. The wording is copied or shortened from the sources named under each heading; examples
are shortened. Formulas use the formula notebook's symbols (σ, x̄, ȳ, dx, dy, N, n, bxy, byx). ICAI writes Sx, Sy for σx, σy.

| Syllabus item | Already in correlation.md / regression-theory.md (section) | Added here |
| --- | --- | --- |
| Correlation: meaning and definition | correlation.md 7.1, 7.2 | — |
| Types of correlation | correlation.md 7.6 | — |
| Degree of correlation | correlation.md 7.7 (a −1 to +1 scale chart only) | §2 |
| Methods: Karl Pearson's | correlation.md: characteristics and definition only (the text stops at "[unclear]") | §3 methods; §4 formulas and the three ways of computing r, including the assumed-mean (short-cut) method; §5 properties, merits, demerits; §6 r from a two-way table |
| Methods: "Bowley's co-efficient variation" | not covered | §1 what it most likely means |
| Probable error | not covered (formula only, in the notebook) | §7 |
| Coefficient of determination | regression-theory.md 8.3 point 7 (one paragraph) | §8 |
| Regression: meaning | regression-theory.md 8.1, 8.2 | — |
| Lines of regression | regression-theory.md 8.6, 8.11 (diagrams) | §9 regression equations |
| Relation between correlation and regression coefficients | regression-theory.md 8.3 points 5 and 7, 8.11, 8.13 | §10 properties of regression coefficients and the relation |
| Estimation through regression equations (univariate table only) | not covered | §11 |

Sources (saved in `sources/`):

- ICAI Foundation Paper 3, Chapter 17 Correlation and Regression: `icai-foundation-p3-ch17-correlation-and-regression.pdf`
  (book pages 17.1–17.62)
- IGNOU MST-002 Descriptive Statistics, Unit 6 Correlation Coefficient: `ignou-mst002-unit6-correlation-coefficient.pdf`
  (book pages 25–44), https://egyankosh.ac.in/handle/123456789/20447
- IGNOU ES-333 Educational Evaluation, Unit 16 Correlation – Its Interpretation and Importance:
  `ignou-es333-unit16-correlation-interpretation.pdf` (book pages 73–88), https://egyankosh.ac.in/handle/123456789/46955
- IGNOU ECO-07 Elements of Statistics, Unit 16 Measures of Skewness: `ignou-eco07-unit16-skewness.pdf`,
  https://egyankosh.ac.in/handle/123456789/13544
- University of Calicut, School of Distance Education, *Quantitative Techniques for Business* (study material, B.Com IV
  Semester): `calicut-sde-quantitative-techniques.pdf`, hosted at https://vskub.ac.in/wp-content/uploads/2020/04/Notes-4.6.1.pdf
- Dayalbagh Educational Institute, ABM 401 Lesson 12, *Correlation: Meaning and Calculations (Karl Pearson's Method)*:
  `dei-correlation-karl-pearson.pdf`, https://vidyaprasar.dei.ac.in/wp-content/uploads/2022/03/ABM-401-Lesson-12.pdf
- Davangere University, B.Com NEP syllabus, 3rd and 4th semesters (2021-22 onwards): `davangere-nep-bcom-3-4-syllabus.pdf`,
  https://davangereuniversity.ac.in/wp-content/uploads/2020/03/commerce-3-4-NEP-SYLLABUS.pdf

ICAI and IGNOU have no section on probable error, so §7 comes from the Calicut and DEI university study material.

---

## 1. "Karl Pearsons and Bowley's co-efficient variation": what it most likely means

Source: Davangere University B.Com NEP syllabus, B.Com 3.2 Business Statistics, PDF p. 7; ICAI Foundation Paper 3, Ch. 14 Unit 2, p. 14.66 Q. 78 (answer p. 14.82); IGNOU ECO-07 Unit 16, p. 55

**Most likely a copying slip in the current syllabus (SEP, w.e.f. 2024-25). No source has a correlation method named after Bowley.** The evidence:

- The previous Davangere B.Com 3.2 syllabus (NEP, 2021-22) had, in Module 2, "Measures of Variation ... and their coefficients
  ... Skewness: Meaning, Measurement using **Karl Pearson and Bowley's measures**", and in Module 4 (Correlation), "Pearson's
  co-efficient of Correlation; Correlation and Probable error; Spearman's Rank Correlation co-efficient". The new line joins
  "Karl Pearson and Bowley's" (the skewness measures) to "co-efficient [of] variation" (Module 4 of the new syllabus).
- In ICAI, "Bowley's formula" is the one that uses three quartiles (Ch. 14 Unit 2, Q. 78: "Three quartiles are used in
  (b) Bowley's formula").
- The older B.Com V semester *Fundamentals of Statistics* papers in this repo (`papers/business-statistics/fundamentals-of-statistics-older-papers.md`)
  ask "Calculate Bowley's co-efficient of skewness" several times.

So, for Module 5, prepare **Karl Pearson's coefficient of correlation and probable error**. If a question does say "Bowley's
coefficient", it means **Bowley's coefficient of skewness**; if it says "coefficient of variation", see
`module-4-dispersion.md` §9. Spearman's rank correlation, which the old syllabus had in the same place, is no longer listed.

**Bowley's coefficient of skewness (IGNOU ECO-07 Unit 16, p. 55):** "This method is based on quartiles."

Sk(B) = [(Q3 − Md) − (Md − Q1)] / [(Q3 − Md) + (Md − Q1)] = (Q3 + Q1 − 2Md) / (Q3 − Q1)

"This method is particularly useful in case of open end distributions and where extreme values are present or when
class-intervals are unequal." "If the value of this coefficient is zero, it is a symmetrical distribution. For positive value,
it is a positively skewed distribution and for a negative value it is a negatively skewed distribution. The range of variation
under this formula is ± 1. But the main drawback of this measure is that it is based on central 50% of the data."

## 2. Degree of correlation

### Five degrees, with values

Source: DEI ABM 401 Lesson 12, p. 158

"There are five degrees of correlation. These are: (i) Perfect correlation, (ii) High degree correlation, (iii) Moderate degree
correlation, (iv) Low degree correlation, and (v) Absence of correlation."

| Degree | Positive | Negative |
| --- | --- | --- |
| Perfect | +1 | −1 |
| High | +0.75 to +1 | −0.75 to −1 |
| Moderate | +0.25 to +0.75 | −0.25 to −0.75 |
| Low | 0 to +0.25 | 0 to −0.25 |
| Absence | 0 | 0 |

### Meaning of each degree

Source: Calicut SDE, Quantitative Techniques for Business, pp. 14 and 18

"Correlation exists in various degrees":

1. **Perfect positive correlation:** "If an increase in the value of one variable is followed by the same proportion of increase
   in other related variable or if a decrease in the value of one variable is followed by the same proportion of decrease in
   other related variable, it is perfect positive correlation." E.g. a 10% rise in price gives a 10% rise in supply.
2. **Perfect negative correlation:** an increase in one variable "is followed by the same proportion of decrease in other related
   variable", or a decrease by the same proportion of increase. E.g. a 10% rise in price gives a 10% fall in demand.
3. **Limited degree of positive correlation:** "When an increase in the value of one variable is followed by a non-proportional
   increase in other related variable", or a decrease by a non-proportional decrease. E.g. a 10% rise in price gives a 5% rise
   in supply.
4. **Limited degree of negative correlation:** an increase "is followed by a non-proportional decrease in other related
   variable", or a decrease by a non-proportional increase. E.g. a 10% rise in price gives a 5% fall in demand.
5. **Zero correlation:** "If there is no correlation between variables it is called zero correlation. In other words, if the
   values of one variable cannot be associated with the values of the other variable, it is zero correlation."

Reading the value of r (p. 18): "When r = +1, it means there is perfect positive relationship between variables. When r = −1,
it means there is perfect negative relationship between variables. When r = 0, it means there is no relationship between the
variables. When 'r' is closer to +1, it means there is high degree of positive correlation between variables. When 'r' is
closer to −1, it means there is high degree of negative correlation between variables. When 'r' is closer to '0', it means
there is less relationship between variables."

### A finer rule of thumb

Source: IGNOU ES-333 Unit 16, 16.8, p. 85

| Size of correlation | Interpretation |
| --- | --- |
| ±1 | Perfect positive/negative correlation |
| ±.90 to ±.99 | Very high positive/negative correlation |
| ±.70 to ±.90 | High positive/negative correlation |
| ±.50 to ±.70 | Moderate positive/negative correlation |
| ±.30 to ±.50 | Low positive/negative correlation |
| ±.10 to ±.30 | Very low positive/negative correlation |
| ±.00 to ±.10 | Markedly low and negligible positive/negative correlation |

The cut-offs differ from source to source: DEI uses 0.25 and 0.75; IGNOU MST-002 Unit 6 (p. 34) calls 0 to 0.25 "weak" and
0.75 to 1 "strong"; the scale chart in correlation.md 7.7 uses 0.2, 0.4, 0.6, 0.8.

## 3. Methods of studying correlation

Source: ICAI Foundation Paper 3, Ch. 17, p. 17.6; Calicut SDE, p. 15

ICAI: "We consider the following measures of correlation: (a) Scatter diagram (b) Karl Pearson's Product moment correlation
coefficient (c) Spearman's rank correlation co-efficient (d) Co-efficient of concurrent deviations."

Calicut: "Correlation between 2 variables can be measured by graphic methods and algebraic methods."
I Graphic methods: 1) scatter diagram, 2) correlation graph. II Algebraic methods: 1) Karl Pearson's co-efficient of
correlation, 2) Spearman's rank correlation method, 3) concurrent deviation method.

The syllabus lists only Karl Pearson's method.

## 4. Karl Pearson's coefficient of correlation: formulas and the three ways of computing it

### Definition and formula

Source: ICAI Foundation Paper 3, Ch. 17, pp. 17.7–17.8

"This is by far the best method for finding correlation between two variables provided the relationship between the two
variables is linear. Pearson's correlation coefficient may be defined as the ratio of covariance between the two variables to
the product of the standard deviations of the two variables."

- r = cov(x, y) / (σx × σy)   … (17.1)
- cov(x, y) = Σ(x − x̄)(y − ȳ) / n = Σxy/n − x̄ȳ   … (17.2)
- σx = √[ Σ(x − x̄)²/n ] = √[ Σx²/n − x̄² ];  σy = √[ Σ(y − ȳ)²/n ] = √[ Σy²/n − ȳ² ]   … (17.3), (17.4)
- Single formula: r = [nΣxy − Σx·Σy] / [ √(nΣx² − (Σx)²) × √(nΣy² − (Σy)²) ]   … (17.5)

### Three ways of computing r

Source: Calicut SDE, Quantitative Techniques for Business, pp. 18–21

"Pearson's correlation co-efficient can be computed in different ways. They are: a) Arithmetic mean method, b) Assumed mean
method, c) Direct method."

1. **Arithmetic (actual) mean method:** "co-efficient of correlation is calculated by taking actual mean."
   r = Σxy / √(Σx² × Σy²), where x = X − x̄ and y = Y − ȳ (the notebook's formula).
2. **Assumed mean method:** "correlation coefficient is calculated by taking assumed mean only."
   r = [NΣdxdy − (Σdx)(Σdy)] / [ √(NΣdx² − (Σdx)²) × √(NΣdy² − (Σdy)²) ],
   "where dx = deviations of X from its assumed mean; dy = deviations of y from its assumed mean."
3. **Direct method:** "coefficient of correlation is calculated without taking actual mean or assumed mean."
   r = [NΣxy − (Σx)(Σy)] / [ √(NΣx² − (Σx)²) × √(NΣy² − (Σy)²) ]

### The assumed-mean (short-cut) method

Source: IGNOU MST-002 Unit 6, 6.7, pp. 38–40; ICAI Foundation Paper 3, Ch. 17, pp. 17.9, 17.12–17.13

- When to use (IGNOU): "When values of variables are big and actual means of variables X and Y ... are not whole number then
  calculation of correlation coefficient by the formula ... is somewhat cumbersome and we have shortcut method in which deviations
  are taken from assumed mean." "Assumed mean may be any value of given variable of our choice."
- r = [nΣdxdy − Σdx·Σdy] / √{ [nΣdx² − (Σdx)²] × [nΣdy² − (Σdy)²] }, where dx = X − Ax, dy = Y − Ay, Ax and Ay the assumed
  means, n the number of pairs.
- "Note: Results from usual method and short-cut method are same." (IGNOU) ICAI gives the reason: "Since correlation
  coefficient remains unchanged due to change of origin" (p. 17.13); "a change of origin reduces the computational labor to a
  great extent" (p. 17.12). Because r is also unchanged by a change of scale (§5), the deviations may be divided by a common
  factor (step deviations), as ICAI does with u = (x − 10)/4 in Example 17.7.

Example (IGNOU Example 3, p. 39): x: 10, 12, 14, 18, 20; y: 5, 6, 7, 10, 12. Ax = 14, Ay = 7.

| x | y | dx = x − 14 | dx² | dy = y − 7 | dy² | dxdy |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | 5 | −4 | 16 | −2 | 4 | 8 |
| 12 | 6 | −2 | 4 | −1 | 1 | 2 |
| 14 | 7 | 0 | 0 | 0 | 0 | 0 |
| 18 | 10 | 4 | 16 | 3 | 9 | 12 |
| 20 | 12 | 6 | 36 | 5 | 25 | 30 |
| Total | | 4 | 72 | 5 | 39 | 52 |

r = [(5 × 52) − (4 × 5)] / √{[(5 × 72) − (4 × 4)] × [(5 × 39) − (5 × 5)]} = 240 / √(344 × 170) = 240 / 241.8264 = 0.99.
"Thus, there is a very high correlation between x and y."

## 5. Properties, merits and demerits of Karl Pearson's coefficient

### Properties

Source: ICAI Foundation Paper 3, Ch. 17, pp. 17.9 and 17.37; IGNOU MST-002 Unit 6, 6.6, pp. 32–34; Calicut SDE, p. 18

1. "The Coefficient of Correlation is a unit-free measure." (ICAI)
2. "The coefficient of correlation remains invariant under a change of origin and/or scale of the variables under
   consideration depending on the sign of scale factors." If u = (x − a)/b and v = (y − c)/d, then r(xy) = (bd / |b||d|) × r(uv):
   the two values are numerically equal and have opposite signs only when b and d differ in sign. (ICAI)
3. "The coefficient of correlation always lies between −1 and 1, including both the limiting values", i.e. −1 ≤ r ≤ 1. (ICAI)
4. "If X and Y are two independent variables then correlation coefficient between X and Y is zero." (IGNOU p. 34) The converse
   is not true: "if the correlation coefficient, due to Pearson, between two variables comes out to be zero, then we cannot
   conclude that the two variables are independent. All that we can conclude is that no linear relationship exists between the
   two variables." (ICAI p. 17.37; e.g. the pairs (−2, 4), (−1, 1), (0, 0), (1, 1), (2, 4) give r = 0 though y = x².)
5. "It measures the degree and direction of change." "It simply measures the correlation and does not help to predict
   causation." (Calicut)
6. "It is the geometric mean of two regression co-efficients", r = √(bxy × byx). (Calicut; see §10 for the sign.)

### Merits

Source: Calicut SDE, p. 24

1. "This is the most widely used algebraic method to measure coefficient of correlation."
2. "It gives a numerical value to express the relationship between variables."
3. "It gives both direction and degree of relationship between variables."
4. "It can be used for further algebraic treatment such as coefficient of determination, coefficient of non-determination etc."
5. "It gives a single figure to explain the accurate degree of correlation between two variables."

### Demerits

Source: Calicut SDE, pp. 24–25

1. "It is very difficult to compute the value of coefficient of correlation."
2. "It is very difficult to understand."
3. "It requires complicated mathematical calculations."
4. "It takes more time."
5. "It is unduly affected by extreme items."
6. "It assumes a linear relationship between the variables. But in real life situation, it may not be so."

## 6. Karl Pearson's r from a two-way (bivariate) frequency table

### Meaning of a bivariate frequency distribution

Source: ICAI Foundation Paper 3, Ch. 17, p. 17.2

"When data are collected on two variables simultaneously, they are known as bivariate data and the corresponding frequency
distribution, derived from it, is known as Bivariate Frequency Distribution." "Usually, we make horizontal classification in
respect of x and vertical classification in respect of the other variable y. Such a distribution is known as Bivariate
Frequency Distribution or Joint Frequency Distribution or Two way classification of the two variables x and y."

### Formula

Source: IGNOU MST-002 Unit 6, 6.8, p. 41; ICAI Foundation Paper 3, Ch. 17, pp. 17.8–17.9 and 17.17

IGNOU form, with dx and dy the (step) deviations of the mid-values from the assumed means:

r = [Σf dx dy − (Σf dx)(Σf dy)/N] / √{ [Σf dx² − (Σf dx)²/N] × [Σf dy² − (Σf dy)²/N] },  N = Σf

ICAI form (17.10), the same thing multiplied through by N (u, v = step deviations of x and y; fio, foj = marginal frequencies
of x and y; fij = cell frequency):

r = [NΣfij u v − Σfio u × Σfoj v] / [ √(NΣfio u² − (Σfio u)²) × √(NΣfoj v² − (Σfoj v)²) ]

### Steps

Source: IGNOU MST-002 Unit 6, 6.8, pp. 40–41 (shortened)

1. Add three columns on the right of the table (f dx, f dx², f dx dy), two columns on the left (mid-value x and dx), three rows
   at the bottom (f dy, f dy², f dx dy) and two rows at the top (mid-value y and dy). fx is the total frequency of each x row
   and fy of each y column.
2. Find the mid-values and dx = x − Ax, or the step deviation dx = (x − Ax)/h, where h makes it a whole number.
3. Do the same for y.
4. Multiply dx by the row frequency to get f dx and Σf dx.
5. Multiply dy by the column frequency to get f dy and Σf dy.
6. Multiply dy² by the column frequency to get Σf dy².
7. Multiply dx² by the row frequency to get Σf dx².
8. For each cell, multiply its dx and dy and write the product in the upper-left corner of the cell.
9. Multiply that product by the cell frequency, write f dx dy in the lower-right corner, total these, and apply the formula.

### Example: ages of husbands and wives

Source: IGNOU MST-002 Unit 6, Example 4, pp. 41–42

| Ages of husbands \ wives | 10–20 | 20–30 | 30–40 | 40–50 | 50–60 | Total |
| --- | --- | --- | --- | --- | --- | --- |
| 15–25 | 6 | 3 | – | – | – | 9 |
| 25–35 | 3 | 16 | 10 | – | – | 29 |
| 35–45 | – | 10 | 15 | 7 | – | 32 |
| 45–55 | – | – | 7 | 10 | 4 | 21 |
| 55–65 | – | – | – | 4 | 5 | 9 |
| Total | 9 | 29 | 32 | 21 | 9 | 100 |

dx = (x − 40)/10 for husbands (mid-values 20 … 60); dy = (y − 35)/10 for wives (mid-values 15 … 55).

| Husbands | f | dx | f dx | f dx² | f dx dy |
| --- | --- | --- | --- | --- | --- |
| 15–25 | 9 | −2 | −18 | 36 | 30 |
| 25–35 | 29 | −1 | −29 | 29 | 22 |
| 35–45 | 32 | 0 | 0 | 0 | 0 |
| 45–55 | 21 | +1 | 21 | 21 | 18 |
| 55–65 | 9 | +2 | 18 | 36 | 28 |
| Total | 100 | | −8 | 122 | 98 |

For the wives' columns, likewise, Σf dy = −8 and Σf dy² = 122. (Row 15–25: 6 × (−2)(−2) + 3 × (−2)(−1) = 24 + 6 = 30.)

r = [98 − (−8)(−8)/100] / √{[122 − (−8)²/100] × [122 − (−8)²/100]} = (98 − 0.64) / √(121.36 × 121.36) = 0.802

ICAI works the same kind of table (marks in Mathematics and Statistics, Example 17.7, p. 17.17) with formula (17.10):
r = (50 × 44 − 8 × 20) / (√(50 × 76 − 8²) × √(50 × 74 − 20²)) = 2040 / (61.1228 × 57.4456) = 0.58.

## 7. Probable error

### Meaning

Source: Calicut SDE, Quantitative Techniques for Business, p. 22; DEI ABM 401 Lesson 12, p. 163

- "**Probable error** (PE) of the co-efficient of correlation is a statistical device which measures the reliability and
  dependability of the value of co-efficient of correlation." (Calicut)
- "After the calculation of coefficient of correlation the next thing is to find out the extent to which it is dependable. For
  this purpose the probable error of the coefficient of correlation is calculated. If probable error is added to and subtracted
  from the coefficient of correlation it would give two such limits within which we can reasonably expect the value of
  coefficient of correlation to vary. It means that if from the same universe another set of random samples was selected, the
  coefficient of correlation between the two variables in the new sample would not fall outside the limits so established." (DEI)

### Formula

Source: Calicut SDE, p. 22; DEI ABM 401 Lesson 12, p. 164

- Probable error = 2/3 standard error = 0.6745 × standard error (Calicut)
- Standard error SE = (1 − r²) / √n
- **PE = 0.6745 × (1 − r²) / √n**  (r = coefficient of correlation, n = number of pairs; the notebook's formula)
- "To make calculations easy, we may use 2/3 in place of 0.6745. It will not affect the result." (DEI)
- Limits of r: upper limit = r + PE, lower limit = r − PE (DEI). "By adding and subtracting PE from coefficient of correlation,
  we can find out the upper and lower limits within which the population coefficient of correlation may be expected to lie."
  (Calicut)

### Interpretation and conditions ("properties of probable error")

Source: DEI ABM 401 Lesson 12, p. 164; Calicut SDE, p. 22

1. "If the value of r is less than the probable error, there is no evidence of correlation." (r < PE)
2. "If the value of r is more than six times of the probable error it is significant correlation." (r > 6 PE); Calicut: "the
   correlation is certain and significant."
3. "If the probable error is not much and if the coefficient of correlation is 0.5 or more it is generally considered to be
   significant."
4. "Probable error as a measure for interpreting coefficient of correlation should be used only when a sample study is being
   made and the sample is unbiased and representative."
5. "Probable error as a measure for interpreting coefficient of correlation should be used only when the number of pairs of
   observations is large. If n is small probable error may give misleading conclusions. In case n is small standard error is used."

### Uses

Source: Calicut SDE, p. 22

1. "PE is used to determine the limits within which the population coefficient of correlation may be expected to lie."
2. "It can be used to test whether the value of correlation coefficient of a sample is significant with that of the population."

### Examples

Source: Calicut SDE, pp. 22–23; DEI ABM 401 Lesson 12, pp. 164–165

- r = 0.6, N = 64: SE = (1 − 0.36)/√64 = 0.64/8 = 0.08; PE = 0.6745 × 0.08 = 0.05396; limits of the population r =
  0.6 ± 0.05396 = 0.54604 to 0.6540. (Calicut)
- N = 25, r = 0.8: PE = 0.6745 × (1 − 0.64)/√25 = 0.049; 6 PE = 0.049 × 6 = 0.294. "r = 0.8 is more than six times the PE ...
  As such coefficient of correlation is significant." (DEI Example 7)

## 8. Coefficient of determination

Source: ICAI Foundation Paper 3, Ch. 17, p. 17.38; Calicut SDE, p. 24

"Correlation coefficient measuring a linear relationship between the two variables indicates the amount of variation of one
variable accounted for by the other variable. A better measure for this purpose is provided by the square of the correlation
coefficient, known as '**coefficient of determination**'. This can be interpreted as the ratio between the explained variance to
total variance." (ICAI)

- r² = Explained variance / Total variance
- "Thus a value of 0.6 for r indicates that (0.6)² × 100% or 36 per cent of the variation has been accounted for by the factor
  under consideration and the remaining 64 per cent variation is due to other factors." (ICAI)
- "The 'coefficient of non-determination' is given by (1 − r²) and can be interpreted as the ratio of unexplained variance to
  the total variance." (ICAI) Calicut writes it K² = 1 − r². Example: r = 0.8 gives r² = 0.64 = 64% and K² = 0.36 = 36%.

## 9. Regression equations (the two lines in formula form)

Source: ICAI Foundation Paper 3, Ch. 17, pp. 17.25–17.28; Calicut SDE, pp. 35 and 40–41

- Regression line of y on x: y = a + bx, where b = byx, "the regression coefficient of y on x". ICAI: "We may define the
  regression line of y on x as the line of best fit obtained by the method of least squares and used for estimating the value of
  the dependent variable y for a known value of the independent variable x." (pp. 17.25–17.26)
- Normal equations: Σy = na + bΣx;  Σxy = aΣx + bΣx²   … (17.16), (17.17)
- byx = cov(x, y)/σx² = r × σy/σx;  a = ȳ − byx × x̄   … (17.18), (17.19)
- y on x: (y − ȳ) = r × (σy/σx) × (x − x̄)   … (17.20)
- x on y: (x − x̄) = r × (σx/σy) × (y − ȳ);  bxy = cov(x, y)/σy² = r × σx/σy   … (17.23), (17.27)
- From raw values: byx = [nΣxy − Σx·Σy] / [nΣx² − (Σx)²];  bxy = [nΣxy − Σx·Σy] / [nΣy² − (Σy)²]   … (17.25), (17.26)
- From deviations about the actual means (x = X − x̄, y = Y − ȳ): bxy = Σxy/Σy², byx = Σxy/Σx² (Calicut p. 41; the notebook's
  formulas).
- "Regression equations are algebraic expressions of the regression lines. Since there are two regression lines, therefore two
  regression equations." (Calicut p. 35)

## 10. Properties of regression coefficients and lines; relation with r

Source: ICAI Foundation Paper 3, Ch. 17, pp. 17.34–17.35 and 17.38; Calicut SDE, pp. 35 and 41

1. "The regression coefficients remain unchanged due to a shift of origin but change due to a shift of scale." If
   u = (x − a)/p and v = (y − c)/q, then byx = (q/p) × bvu and bxy = (p/q) × buv. (ICAI)
2. "The two lines of regression intersect at the point (x̄, ȳ)", i.e. the solution of the two equations gives the two means. (ICAI)
3. "The coefficient of correlation between two variables x and y is the simple geometric mean of the two regression
   coefficients. The sign of the correlation coefficient would be the common sign of the two regression coefficients."
   r = ±√(byx × bxy). "If both the regression coefficients are negative, r would be negative and if both are positive, r would
   assume a positive value." (ICAI)
4. "There are two regression coefficients. They are bxy and byx." "Both the regression coefficients must have the same signs. If
   one is +ve, the other will also be a +ve value." (Calicut p. 41)
5. "The two lines of regression coincide i.e. become identical when r = −1 or 1 or in other words, there is a perfect negative or
   positive correlation." "If r = 0 Regression lines are perpendicular to each other." (ICAI p. 17.38; Calicut p. 35)

**Relation between correlation and regression coefficients (ICAI (17.18), (17.23), (17.30)):**

- byx = r × σy/σx
- bxy = r × σx/σy
- r² = byx × bxy, so r = ±√(byx × bxy), with the common sign of the two coefficients.

## 11. Estimation through regression equations

Source: ICAI Foundation Paper 3, Ch. 17, Example 17.15, pp. 17.28–17.30; Example 17.20, pp. 17.35–17.37

"In regression analysis, we are concerned with the estimation of one variable for a given value of another variable ... on the
basis of an average mathematical relationship between the two variables." (p. 17.25) To estimate y for a given x, put x into
the regression equation of y on x; to estimate x for a given y, use the equation of x on y.

"(Univariate table only)" in the syllabus most likely means the regression problems use plain pairs of x and y values, not a
two-way frequency table.

**Example 17.15:** x: 2, 4, 5, 5, 8, 10; y: 6, 7, 9, 10, 12, 12. Estimate y when x = 13 and x when y = 15.

- n = 6, Σx = 34, Σy = 56, Σxy = 351, Σx² = 234, Σy² = 554; x̄ = 5.6667, ȳ = 9.3333
- cov(x, y) = 351/6 − 5.6667 × 9.3333 = 5.6110; σx² = 234/6 − 5.6667² = 6.8885; σy² = 554/6 − 9.3333² = 5.2228
- y on x: byx = 5.6110/6.8885 = 0.8145; a = 9.3333 − 0.8145 × 5.6667 = 4.7178; **y = 4.7178 + 0.8145x**.
  When x = 13, y = 4.7178 + 0.8145 × 13 = 15.3063.
- x on y: bxy = 5.6110/5.2228 = 1.0743; a = 5.6667 − 1.0743 × 9.3333 = −4.3601; **x = −4.3601 + 1.0743y**.
  When y = 15, x = −4.3601 + 1.0743 × 15 = 11.75.

**Given the two equations (Example 17.20):** 7x − 3y − 18 = 0 and 4x − y − 11 = 0.

- Means: "Since the two lines of regression intersect at the point (x̄, ȳ)", solve 7x̄ − 3ȳ − 18 = 0 and 4x̄ − ȳ − 11 = 0:
  x̄ = 3, ȳ = 1.
- Which line is which: assume 7x − 3y − 18 = 0 is y on x, so y = −6 + (7/3)x and byx = 7/3; then 4x − y − 11 = 0 is x on y,
  x = 11/4 + (1/4)y, bxy = 1/4. r² = byx × bxy = 7/3 × 1/4 = 7/12 < 1. "Since |r| ≤ 1 ⇒ r² ≤ 1, our assumptions are correct."
- r = √(7/12) = 0.7638, positive "since both the regression coefficients are positive".

## 12. Formulas: sources compared with the formula notebook

- r = Σxy / √(Σx² × Σy²) with x = X − x̄, y = Y − ȳ: the same as the actual-mean method (Calicut p. 19).
- PE = 0.6745 × (1 − r²)/√n: the same in Calicut and DEI.
- Notebook: "r = √(bxy × byx)". ICAI: r = ±√(byx × bxy), taking the common sign of the two regression coefficients.
- Notebook: bxy = Σdxdy/Σdy², byx = Σdxdy/Σdx². These hold when dx and dy are deviations from the actual means. From assumed means
  or raw values, use ICAI's bxy = [nΣxy − Σx·Σy]/[nΣy² − (Σy)²] with the deviations in place of x and y (regression coefficients
  are unchanged by a shift of origin).
- Calicut's printed assumed-mean formulas for bxy and byx (p. 41) drop the n and repeat Σdy² in both denominators; they are not
  copied here.

## Not found in any source

- A correlation method named after Bowley (ICAI, IGNOU, Calicut and DEI have none; see §1).
- Probable error in ICAI or IGNOU material: neither covers it, so §7 relies on two university study materials (Calicut, DEI).
- A rule that "both regression coefficients cannot be greater than 1 at the same time": not stated as a property; ICAI only uses
  r² = byx × bxy ≤ 1 to identify the lines (§11).
- A worked example on the ages of fathers and sons: the nearest is IGNOU's ages of husbands and wives (§6).
- Regression from a two-way frequency table: not added, since the syllabus limits regression to univariate tables.
