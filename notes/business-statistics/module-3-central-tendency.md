# Module 3: Measures of Central Tendency (Averages)

Study notes written 8 December 2026 for the syllabus topics in `syllabus.md` (Module 3). The student's
`formula-notebook/formula-notebook.md` had formulas only; the theory below is copied from the sources (wording
kept, examples shortened). Formulas are written in the notebook's symbols where the source uses other letters.

Sources:

- **ICAI** Foundation Paper 3 (Statistics), Ch. 14 Unit 1, `sources/icai-foundation-p3-ch14-unit1-central-tendency.pdf`
  (book pages 14.1–14.29).
- **IGNOU** ECO-07 Elements of Statistics, Block 3 "Measures of Central Tendency" (printed page numbers):
  Unit 10 Concept of Central Tendency and Mean, pp. 5–27, `sources/ignou-eco07-unit10-central-tendency-and-mean.pdf`;
  Unit 11 Median, pp. 28–47, `sources/ignou-eco07-unit11-median.pdf`;
  Unit 12 Mode, pp. 48–68, `sources/ignou-eco07-unit12-mode.pdf`;
  Unit 13 Geometric, Harmonic and Moving Averages, pp. 69–89, `sources/ignou-eco07-unit13-geometric-harmonic-moving-averages.pdf`.
- **NCERT** Class 11 Statistics for Economics, Ch. 5 Measures of Central Tendency (only for two gaps; read as text
  from https://ncert.nic.in/textbook/pdf/kest105.pdf, PDF not saved).

Notebook symbols used below: **IS** individual series, **DS** discrete series, **CS** continuous series, n = number of
items, N = total frequency (Σf), A = assumed mean, C = class interval (common factor), d = x − A, d' = (x − A)/C,
L1 = lower limit of the class, L2 = upper limit, f = frequency of the class, c = cumulative frequency of the class
before it, m = N/2, x̄ = mean, M = median, Z = mode.

---

## 1. Introduction and meaning of central tendency (average)

Source: ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.2; IGNOU ECO-07 Unit 10, pp. 5–6 and 24; NCERT Class 11 Statistics for Economics, Ch. 5, p. 59

- If the characteristics of the data are to be properly understood, it is necessary to summarise and analyse the
  data further. The first step in that direction is the computation of Average or Central Tendency, which gives a
  bird's-eye view of the entire data. (IGNOU p. 5)
- In many a case, like the distributions of height, weight, marks, profit, wage and so on, starting with rather low
  frequency, the class frequency gradually increases till it reaches its maximum somewhere near the central part of
  the distribution and after which the class frequency steadily falls to its minimum value towards the end. (ICAI)
- **Definition (ICAI p. 14.2):** Central tendency may be defined as the tendency of a given set of observations to
  cluster around a single central or middle value and the single value that represents the given set of observations
  is described as a measure of central tendency or, location, or average.
- Hence, it is possible to condense a vast mass of data by a single representative value. A company is recognized by
  its high average profit, an educational institution is judged on the basis of average marks obtained by its
  students and so on. The central tendency also facilitates us in providing a basis for comparison between different
  distributions. (ICAI p. 14.2)
- In the general pattern of distribution, in the data we may identify a value around which many other items of the
  data congregate. This is a value which is somewhere in the central part of the range of all values. When this
  typical item of the data is towards the central part of the data, it is known as **Central Tendency**. As it
  indicates the location of the clustering of items, it is also called a **measure of location**. Just as the title of
  an essay gives the central theme of the essay, the central tendency of the numerical data gives the central idea of
  the entire data. (IGNOU p. 6)
- These measures are called Averages or Measures of Central Tendency or Measures of Location. (IGNOU p. 6)
- **Key words (IGNOU p. 24):** *Central Tendency:* A single value that has a tendency to be somewhere at the centre and
  within the range of all values. *Measure of Location:* A measure which is a point of location around which other
  individual values of data set congregate.
- The main characteristics of the data are represented by a single figure known as 'an average' or 'a mean'. It is the
  point of location around which individual values cluster. (IGNOU p. 24)
- Central tendency summarises the data in a single value in such a way that this single value can represent the entire
  data. The measuring of central tendency is a way of summarising the data in the form of a typical or representative
  value. (NCERT p. 59)

## 2. Objectives (functions) of averages

Source: IGNOU ECO-07 Unit 10, section 10.4, p. 7

1. **To supply one single value that describes the characteristics of the entire data:** An average reduces the complex
   mass of data into a single representative value which enables us to grasp the salient features of data, without
   getting lost in its details. Thousands or lakhs of values can be, thus, represented by a single value. (For example,
   the average salary of the workers of a big factory = total pay bill ÷ number of workers.)
2. **To facilitate comparison:** It is not easy to compare the two sets of huge raw data. But the two different data sets
   could be easily compared by working out their averages. Comparison can be made either at a point of time or over a
   period of time. (For example, the current year sales of two firms A and B.) The same measure of average should be
   used for comparing two data sets: comparing the mean income of one locality with the median income of another is not
   reasonable.
3. **To facilitate statistical inference:** To draw inferences about the unknown measures or 'parameters' of the
   population, we depend on values calculated from sample. This process is known as statistical inference. An average
   obtained from a sample is helpful in estimating the average of the population.
4. **To help the decision-making process:** The averages are computed to help the managers in decision-making. The
   managers are often interested in knowing normal output of a plant, representative sales volume, overall productivity
   index, price index, etc.

## 3. Requisites (characteristics) of a good average

Source: IGNOU ECO-07 Unit 10, section 10.3, pp. 6–7; ICAI Foundation Paper 3, Ch. 14 Unit 1, section 14.1.2, p. 14.2

As suggested by the eminent statisticians **Yule and Kendall**, an ideal average should possess the following
characteristics (IGNOU):

1. **Easy to understand and simple to compute:** It should be easy to make out an average and its computation should
   also be simple.
2. **Rigidly defined:** An average should be rigidly defined by a mathematical formula so that the same answer is
   derived by different persons who try to compute it. It should not depend on the personal prejudice or bias of a
   person computing it.
3. **Based on all items in the data:** For calculating an average, each and every item of the data set should be
   included. Not a single item should be dropped, otherwise the value of the average may change.
4. **Not to be unduly affected by extreme items:** A single extreme value i.e., a maximum value or a minimum value, can
   unduly affect the average. A too small item can reduce the value of an average, and a too big item can inflate its
   value to a large extent. If the average is changing with the inclusion or exclusion of an extreme item, then it is
   not a truly representative value of the data set.
5. **Capable of further algebraic treatment:** An average should be amenable to further algebraic treatment. For
   example, if we are given the averages of three data sets of similar type, it should be possible to obtain the
   combined average of all those three data sets.
6. **Sampling stability:** If we take different samples from the aggregate, the average of any sample should
   approximately turn out to be the same as those of other samples.

ICAI's criteria for an ideal measure of central tendency (p. 14.2): (i) It should be properly and unambiguously
defined. (ii) It should be easy to comprehend. (iii) It should be simple to compute. (iv) It should be based on all the
observations. (v) It should have certain desirable mathematical properties. (vi) It should be least affected by the
presence of extreme observations.

## 4. Types of measures of central tendency

Source: IGNOU ECO-07 Unit 10, section 10.5, pp. 7–8; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.2

IGNOU:

1. **Mathematical averages:** (i) Arithmetic Mean, (ii) Geometric Mean, (iii) Harmonic Mean. All these measures can be
   either simple or weighted.
2. **Averages of position:** (i) Median, (ii) Mode.
3. **Special averages:** (i) Moving Average, (ii) Progressive Average. These special averages are commonly used in the
   analysis of the time series data relating to business.

ICAI: (i) Mean: Arithmetic Mean (AM), Geometric Mean (GM), Harmonic Mean (HM); (ii) Median (Me); (iii) Mode (Mo).

---

## 5. Arithmetic mean

### 5.1 Meaning and definition

Source: IGNOU ECO-07 Unit 10, section 10.6, p. 8 and key words p. 24; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.2

- For a given set of observations, the AM may be defined as the sum of all the observations divided by the number of
  observations. (ICAI p. 14.2)
- The arithmetic mean is commonly known as mean. It is a measure of central tendency because other figures of the data
  congregate around it. Arithmetic mean is obtained by dividing the sum of the values of all observations in the given
  data set by the number of observations in that set. It is the most commonly used statistical average in the
  disciplines such as commerce, management, economics, finance, production, etc. The arithmetic mean is also called as
  simple Arithmetic Mean. (IGNOU p. 8)
- Normally, arithmetic mean is denoted by x̄, which is read as 'X bar'. (IGNOU p. 8)

### 5.2 Formulas

Source: IGNOU ECO-07 Unit 10, section 10.7, pp. 8–11; ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.2–14.5

| Series | Direct method | Short-cut (assumed mean) | Step deviation |
| --- | --- | --- | --- |
| IS | x̄ = Σx / n | x̄ = A + Σd / n, d = x − A | — |
| DS | x̄ = Σfx / N | x̄ = A + Σfd / N, d = x − A | — |
| CS | x̄ = Σfx / N, x = mid-value | x̄ = A + Σfd / N, d = x − A | x̄ = A + (Σfd' / N) × C, d' = (x − A) / C |

- IGNOU writes N as Σf (or n) and writes the mid-value of a class as m (x̄ = Σfm / Σf); same formulas.
- The short-cut method is based on the fact that the algebraic sum of the deviations of a series of individual
  observations from their mean is always equal to zero. Any value can be taken as an assumed mean, but the value of
  variable x in a centrally located class should be chosen. Σfd / Σf is also called a correction factor. (IGNOU pp. 9–10)
- Continuous series: you assume that all the items of a class interval are uniformly spread out in that group, so the
  values of items belonging to a group are taken as equal to the mid-point of that group. After this stage there is no
  difference between a continuous series and a discrete series. The methods would be the same for both inclusive and
  exclusive class intervals. (IGNOU p. 11; ICAI p. 14.3 says the same: "on the assumption that all the values
  belonging to the i-th class interval are equal to xi")
- Step deviation: if the deviations from assumed mean have some common factor, a further reduction in the size of
  deviations is possible by dividing deviations by the common factor 'c'. If all class intervals are equal, the class
  interval will be the common factor. (IGNOU p. 11)
- A is usually taken as the middle-most mid-value for an odd number of class intervals and any one of the two
  middle-most mid-values for an even number of class intervals. (ICAI p. 14.4)
- Example (ICAI Example 14.1.3, p. 14.5, shortened): classes 350–369 … 470–489, N = 308, A = 419.50, C = 20,
  Σfd' = −43. x̄ = 419.50 + (−43 / 308) × 20 = 419.50 − 2.79 = **416.71**.
- Notebook check: same formulas as notebook p. 5 (mean, deviation and step deviation). The notebook's IS step deviation
  x̄ = A + (Σd'/n) × C is not printed separately in either source (they print step deviation for grouped data only).

### 5.3 Weighted arithmetic mean (brief)

Source: IGNOU ECO-07 Unit 10, section 10.8, pp. 15–17 and key words p. 24; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.18

- In all the simple methods we presume that all the items of the given data set have equal importance. In practical
  situations some items are of greater importance than the others; then weights are assigned and a weighted arithmetic
  mean is worked out (for example, the cost of living index). (IGNOU p. 15)
- **Formula:** Weighted x̄ = Σwx / Σw (w = weights). (IGNOU p. 15; ICAI formula 14.1.20)
- Key word: an average whose component items are assigned weights according to their relative importance. (IGNOU p. 24)
- Weights may be either actual or estimated; if actual weights are not available, some arbitrary weights may be
  assigned. Weights are not frequencies: they only give the relative importance of the items. (IGNOU pp. 15–16)
- Comparison with simple mean (IGNOU p. 16): (1) if all items are given equal importance, weighted mean = simple mean;
  (2) if large items are given large weights and small items small weights, weighted mean > simple mean; (3) if large
  items are given small weights and small items large weights, weighted mean < simple mean.
- Uses (IGNOU p. 17): when the given items are of unequal importance; when averaging percentages computed with different
  numbers of items in the denominator; when means of several groups are to be combined. Specifically: construction of
  index numbers; standardised birth and death rates; average output per machine where machines are of varying
  capacities; average wages of skilled, semi-skilled and unskilled workers of a factory.

### 5.4 Properties of arithmetic mean

Source: IGNOU ECO-07 Unit 10, section 10.9, pp. 17–19; ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.6–14.7

IGNOU:

1. The sum of the deviations of the individual items from the arithmetic mean is always zero, i.e. Σ(x − x̄) = 0. The sum
   of positive deviations from the mean is equal to the sum of negative deviations; therefore mean is also known as the
   centre of gravity.
2. The sum of the squares of deviations from the arithmetic mean is minimum, i.e. it is always less than the sum of
   squares of deviations of the items taken from any other value: Σ(x − x̄)² is always minimum.
3. If the number of items and mean are known, the total of the items can be obtained by multiplying the mean by the
   number of items, i.e. Σx = n x̄. (For example, 100 workers × average wage Rs. 400 = wage bill Rs. 40,000.)
4. If we add or delete an observation which is equal to mean, the arithmetic mean remains unaffected.
5. If each of the values of a variable x is increased or decreased by some constant C, the arithmetic mean also
   increases or decreases by C. Similarly, when the values are multiplied by a constant k, the arithmetic mean is also
   multiplied by k.
6. If we have the arithmetic mean and number of items of two or more related groups, we can have a combined mean:
   **x̄12 = (n1 x̄1 + n2 x̄2) / (n1 + n2)**. The combined mean is the weighted average of the means of different groups,
   weights being the number of items in each group.

ICAI adds: if all the observations assumed by a variable are constants, say k, then the AM is also k; and AM is affected
due to a change of origin and/or scale: if y = a + bx, then ȳ = a + b x̄. (ICAI pp. 14.6–14.7)

### 5.5 Merits of arithmetic mean

Source: IGNOU ECO-07 Unit 10, section 10.10, pp. 20–21

1. It is easy to understand and simple to compute. It is the widely used summary measure.
2. It is rigidly defined.
3. It acts as a single representative figure of the whole data set.
4. It is based on all items of the data. It does not depend on its position in the series.
5. It lends itself to further mathematical treatment.
6. It is useful in further statistical analysis. It is used in the computation of other statistical measures like
   standard deviation, coefficient of variation, coefficient of skewness, etc.
7. It is characterised as a centre of gravity — a point of balance.
8. For various sampling methods, the simple mean is an unbiased estimate of the population mean.

### 5.6 Demerits (limitations) of arithmetic mean

Source: IGNOU ECO-07 Unit 10, section 10.10, p. 21; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.19

1. It is unduly affected by extreme values. Very small or very big values in the data unduly affect the value of mean.
   Therefore, for the distribution where concentration is on small or big values, the mean will not be a proper average
   to yield a representative figure.
2. For the open-ended distribution, mean cannot be computed with accuracy. For example, in an income distribution
   starting with the class 'below 500' and ending with 'above 5,000', mean cannot be computed without making assumptions
   regarding the values of two extremes. As a result, error may creep in.
3. Mean is not useful for studying the qualitative phenomena e.g., beauty, honesty, intelligence, etc.
4. For the reasonably normal (bell shaped) distribution, mean can act as a good measure of central tendency. But for a
   U-shaped distribution (high frequency in the beginning, low in the middle and again high towards the end) it hardly
   succeeds to be a point of location around which other individual values congregate.
5. Mean does not lead a life of its own. For example, the statement that the average number of children in Indian family
   is 4.8 does not imply that there is even a single family having 4.8 children.
6. For non-homogeneous data, average may give misleading conclusion. (For example, sales of units A: 30, 25, 20, 15, 10
   and B: 10, 15, 20, 25, 30 have the same average, yet unit B is thriving whereas unit A is flickering.)

ICAI (p. 14.19): The strongest drawback of arithmetic mean is that it is very much affected by extreme observations. In
case of frequency distribution, mean cannot be advocated for open-end classification.

### 5.7 Uses of arithmetic mean

Source: IGNOU ECO-07 Unit 13, section 13.6, pp. 84–85; IGNOU ECO-07 Unit 10, p. 20

- If the purpose is to give all the items of the series an equal importance, arithmetic mean will be a proper average.
  (p. 84)
- If the data is evenly spread out and does not display wide variations, the arithmetic mean will be an appropriate
  average. Average cost of production is an example of it. (p. 85)
- If an average is to be used for further algebraic treatment, arithmetic mean is considered to be the best as it is
  very widely used. (p. 85)
- It is used in the computation of other statistical measures like standard deviation, coefficient of variation,
  coefficient of skewness, etc. (Unit 10, p. 20)

---

## 6. Median

### 6.1 Meaning and definition

Source: IGNOU ECO-07 Unit 11, section 11.2, p. 28 and key words p. 44; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.7

- **ICAI (p. 14.7):** As compared to AM, median is a positional average which means that the value of the median is
  dependent upon the position of the given set of observations. Median, for a given set of observations, may be defined
  as the middle-most value when the observations are arranged either in an ascending order or a descending order of
  magnitude.
- **IGNOU (p. 28):** The median is also a measure of central tendency. Unlike arithmetic mean, this median is based on the
  position of a given observation in a series arranged in an ascending or descending order. Therefore, it is called a
  positional average. Simply, median refers to the middlemost value of the variable when they are arranged in order of
  magnitude. The position of the median in a series is such that an equal number of items lie on either side of it.
  **Median of a given series is the value of the variable that divides the series into two equal parts. It is the most
  central point of a series where half of the items lie above this value and the remaining half lie below this value.**
  In the case of a frequency curve the median is that value of the variable which splits the area into two equal parts.
- Key words (IGNOU p. 44): *Median:* The value of the variate that divides the series into two equal parts.
  *Positional Average:* An average based on the position of a given observation in a series arranged in the order of
  magnitude.

### 6.2 Formulas

Source: IGNOU ECO-07 Unit 11, section 11.3, pp. 29–31; ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.7–14.9

**IS (ungrouped data):** arrange the data in ascending or descending order. M = size of ((n + 1) / 2)th item.

- When n is odd: the ((n + 1)/2)th item itself. (9 items 3, 4, 5, 6, 7, 8, 9, 10, 11 → 5th item = 7.) (IGNOU p. 29)
- When n is even: the median is taken as the arithmetic mean of the two middle values. (8 items arranged 3, 8, 11, 16,
  20, 32, 36, 41 → 4.5th item = (16 + 20)/2 = 18.) By convention the 4.5th item is the 4th item plus half of the
  difference between the 4th and 5th items, which gives the same answer. (IGNOU p. 29; ICAI p. 14.8)

**DS:** first arrange the data in ascending or descending order. Then find out the cumulative frequencies. Median being
the ((N + 1)/2)th item, locate the value corresponding to (N + 1)/2, or next higher than that, in the column of
cumulative frequencies; the corresponding value of the variable is the median. (IGNOU pp. 29–30)
Example (IGNOU Illustration 1): N = 393, (393 + 1)/2 = 197th item, which falls in the class with cf 214; the value there is
20, so median marks = 20.

**CS:** N/2 is taken in place of (N + 1)/2 to locate the median class (m = N/2). Then (IGNOU p. 31, Method 3):

**M = L1 + ((L2 − L1) / f) × (m − c)**

where L1 = lower limit of the median class, L2 = upper limit of the median class, f = simple frequency of the median
class, c = cumulative frequency of the class preceding the median class, m = N/2.

- Same thing in IGNOU's Method 1 (p. 30): M = L1 + ((N/2 − c) / f) × i, i = class interval of the median class.
- ICAI formula 14.1.7 (p. 14.8): Me = l1 + ((N/2 − Nl) / (Nu − Nl)) × C, where Nl and Nu are the less-than cumulative
  frequencies at the lower and upper boundaries of the median class (so Nu − Nl = f, Nl = c, C = l2 − l1).
- When cumulative frequencies are calculated from the higher values side (IGNOU Method 2, p. 30):
  M = L2 − ((N/2 − c) / f) × i, where c = cumulated frequency of the class next to the median class.
- All these methods produce exactly the same result. In case of median the assumption is that items are uniformly
  spread out in a class interval, whereas in the case of arithmetic mean it is assumed that the values of all items of a
  class interval are equal to the mid-point of that class interval. (IGNOU p. 31)
- Example (ICAI Example 14.1.6, pp. 14.8–14.9, shortened): N = 308, N/2 = 154 lies between cf 119 and 201, so the median
  class is 409.50–429.50, c = 119, f = 201 − 119 = 82. M = 409.50 + ((154 − 119)/82) × 20 = 409.50 + 8.54 = **418.04**.
- Notebook check: the notebook's CS formula M = L1 + ((L2 − L1)/f) × (m − c), m = N/2, is IGNOU's Method 3 exactly; IS
  and DS ((n + 1)/2 and (N + 1)/2) also match.

### 6.3 Graphic location of median

Source: IGNOU ECO-07 Unit 11, section 11.7, p. 41

1. "Less than" ogive curve and "more than" ogive curve are drawn. From the point of intersection of these two curves, a
   perpendicular is drawn on X-axis (its foot is the median).
2. Only one ogive curve, namely "less than" ogive, is drawn (variable on X-axis, cumulative frequency on Y-axis). On the
   Y-axis the number N/2 is located; a horizontal line is drawn from it to the ogive; from the point where it meets the
   curve a perpendicular is drawn on the X-axis. The point where it meets the X-axis is the median.

(Notebook: "Ogive curve = median.")

### 6.4 Properties of median

Source: IGNOU ECO-07 Unit 11, section 11.4, pp. 34–35; ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.10–14.11

1. The sum of the absolute deviations (i.e., deviations ignoring signs) from the median is minimum, i.e. Σ|x − M| is the
   minimum.
2. It is not affected by the extreme items. It is of course affected by the number of items.
3. For an open-ended distribution, median is the more suitable average (for example, median income).
4. For the qualitative information, median is probably the only suitable measure of central tendency.
5. The median can be located graphically.
6. It is easy to compute and lucid to understand. In some cases it is obtained even by an inspection.

ICAI adds: we cannot treat median mathematically the way we can do with arithmetic mean; if y = a + bx, the median of y is
a + b × (median of x). (pp. 14.10–14.11)

### 6.5 Merits of median

Source: IGNOU ECO-07 Unit 11, section 11.5, p. 35

1. For an open-ended distribution, such as income distribution, the median gives a more representative value.
2. Since median is not distorted by the extreme items, in some cases it is preferred over mean as the latter is likely
   to be distorted by extreme values.
3. For dealing the qualitative phenomena, median is the most suitable average.
4. Since median minimises the total absolute deviations, median is preferred in the situations wherein the total
   geographical distance is to be minimised (for example, the city at a median distance as the place for a conference
   of executives from five cities lying almost in a straight line).
5. While taking a decision to buy a particular brand of tyre, when only one or two tyres are to be bought, the brand with
   greater median run will be preferred. Similarly, in buying a washing machine, the machine with greater median life
   will be preferred.

### 6.6 Demerits (limitations) of median

Source: IGNOU ECO-07 Unit 11, section 11.5, p. 35; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.19

1. Median is not capable of algebraic treatment. That means we cannot have a combined median of two or more groups,
   unless all the items of the groups are known.
2. It is described, sometimes, as an insensitive measure as it is not based on all items of the series.
3. It is affected more by sampling fluctuations than the value of mean.
4. The computational formula of a median is in a way an interpolation under the assumption that the items in the median
   class are uniformly distributed, which is not very true.
5. The impression created by median in some cases may be illusory and deceptive because its value is determined
   strictly by the value of middle observation(s). (For example, in lotteries the median value of the prize won by a
   ticket is always zero.)

### 6.7 Uses of median

Source: IGNOU ECO-07 Unit 11, section 11.8 (Let Us Sum Up), p. 44; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.19

The median is very useful in the following situations: (1) where mean is likely to be distorted by the extreme items,
(2) when the study is regarding the qualitative phenomena, (3) where the purpose is to minimise the geographical
distance, and (4) where the 'buy' decision is to be made as regards the specific make or type of a household appliance
like a washing machine. (IGNOU) Median is the most appropriate measure of central tendency for an open-end
classification. (ICAI)

---

## 7. Quartiles (with deciles and percentiles)

### 7.1 Meaning

Source: ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.11; IGNOU ECO-07 Unit 11, section 11.6, p. 37 and key words p. 44

- **Partition values** may be defined as values dividing a given set of observations into a number of equal parts. (ICAI)
  Median splits the series into two equal parts; other positional measures partition the series into four, ten or 100
  equal parts: quartiles, deciles and percentiles. They are the measures of non-central location. (IGNOU p. 37)
- **Quartiles** are values dividing a given set of observations into four equal parts. So there are three quartiles –
  first quartile or lower quartile Q1, second quartile or median Q2 (Me), and third quartile or upper quartile Q3. (ICAI)
- The first quartile (Q1), known as lower quartile, is the value of a variate below which there are 25% of the
  observations and above which there are 75% of the observations. The second quartile (Q2) divides the distribution into
  two equal parts, so Q2 is the same as median. The third quartile (Q3), known as upper quartile, is the value of a
  variate below which there are 75% observations and above which there are 25% observations. Q1 < Q2 < Q3. (IGNOU p. 37)
- **Deciles** divide the series into 10 equal parts (nine deciles D1 … D9; D5 is the median). **Percentiles** divide it
  into 100 equal parts (P1 … P99). P25 = Q1, P50 = D5 = Q2 = median, P75 = Q3, P10 = D1. (IGNOU pp. 37–38)

### 7.2 Formulas

Source: IGNOU ECO-07 Unit 11, section 11.6, pp. 37–38; ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.11–14.12

**IS and DS** (data arranged in ascending order; for DS use the cumulative frequency column):

- Q1 = size of ((N + 1)/4)th item; Q2 = size of (2(N + 1)/4)th item; Q3 = size of (3(N + 1)/4)th item.
- Dj = size of (j(N + 1)/10)th item; Pj = size of (j(N + 1)/100)th item.
- ICAI: for unclassified data, the pth quartile is given by the (n + 1)p th value, p = 1/4, 2/4, 3/4.
- A fractional position is read between two items: Q1 = 2.75th value = 2nd value + 0.75 × (3rd value − 2nd value).
  (ICAI Example 14.1.8, p. 14.12: wages arranged 50, 56, 65, …; Q1 = 56 + 0.75 × (65 − 56) = Rs 62.75.)

**CS:** locate the class with q1 = N/4 (for Q1) or q3 = 3N/4 (for Q3) in the cumulative frequency column, then

- **Q1 = L1 + ((L2 − L1) / f) × (q1 − c)**, q1 = N/4
- **Q3 = L1 + ((L2 − L1) / f) × (q3 − c)**, q3 = 3N/4

(IGNOU p. 37 writes Qj = L1 + ((jN/4 − c)/f) × i, j = 1, 2, 3; ICAI formula 14.1.8 writes l1 + ((Np − Nl)/(Nu − Nl)) × C.)
Deciles and percentiles in CS: Dj = L1 + ((jN/10 − c)/f) × i; Pj = L1 + ((jN/100 − c)/f) × i. (IGNOU p. 38)

- Graphically: on the less-than ogive locate jN/4 (quartile), jN/10 (decile) or jN/100 (percentile) on the Y-axis and
  proceed as for the median. (IGNOU p. 41; ICAI p. 14.12)
- Notebook check: notebook p. 4 (q1 = N/4, q3 = 3N/4) matches the sources; notebook p. 3 writes "Q1 = (N + 1)/4" and
  "Q3 = 3(N + 1)/4" beside the CS formula, but both sources use N/4 and 3N/4 for a continuous series ((N + 1)/4 only for
  IS and DS).

---

## 8. Mode

### 8.1 Meaning and definition

Source: ICAI Foundation Paper 3, Ch. 14 Unit 1, section 14.1.5, p. 14.14; IGNOU ECO-07 Unit 12, section 12.2, p. 48 and key words p. 66

- **ICAI (p. 14.14):** For a given set of observations, mode may be defined as the value that occurs the maximum number
  of times. Thus, mode is that value which has the maximum concentration of the observations around it. This can also be
  described as the most common value with which, even, a layman may be familiar with.
- **IGNOU (p. 48):** Mode is the value of a variate which is repeated most often in the data set. The genesis of the word
  'mode' lies in the French word 'le mode' that means fashion. Mode is, therefore, considered to be the most common or
  most fashionable value. Mode is often considered to be that value of the variate which occurs most frequently. But it
  is not exactly true for every frequency distribution. Rather it is that value of the variate around which the other
  items tend to concentrate most heavily. It shows the centre of concentration of the frequency in and around a given value. It is not the centre of
  gravity like mean. It is a positional measure similar to median.
- Key word (IGNOU p. 66): *Mode:* The value of the variate around which the other items tend to concentrate most heavily.
- Mode is not always defined (marks 50, 60, 35, 40, 56: no modal mark). A distribution with more than one mode is
  multi-modal; bi-modal is one having two modes. (ICAI p. 14.14)

### 8.2 Formulas

Source: IGNOU ECO-07 Unit 12, section 12.3, pp. 49–51 and 54–57; ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.14–14.15

**IS:** For an ungrouped data mode is found out simply by inspection. The value that occurs most frequently is taken as
the mode (ages 5, 6, 4, 10, 7, 6, 9, 2, 8, 6 → mode 6 years). There may be no mode (5, 10, 15, 20, 25, 30) or more than
one mode (bi-modal, tri-modal). (IGNOU p. 49)

**DS:** mode can be determined just by inspection: the value of the variate around which the items are most heavily
concentrated (the value with the highest frequency). Difficulty arises when nearly equal concentrations are found in two
or more neighbouring classes; then a **grouping table** (six columns) and an **analysis table** are prepared to locate
the modal class. (IGNOU p. 49)
Notebook check: the notebook says "which frequency is higher, it is mode"; IGNOU adds grouping and analysis tables when
the highest frequency is close to its neighbours.

**CS:** Step 1: find the modal class (by inspection, or grouping and analysis tables). Step 2 (IGNOU pp. 50–51):

**Z = L1 + ((f1 − f0) / (2f1 − f0 − f2)) × (L2 − L1)**

where L1 = lower limit of the modal class, f1 = frequency of the modal class, f0 = frequency of the class preceding the
modal class, f2 = frequency of the class succeeding the modal class, L2 − L1 = class interval (i).

- IGNOU uses the notebook's symbols. ICAI (formula 14.1.9, p. 14.14) writes the same formula as
  Mode = l1 + ((f0 − f−1) / (2f0 − f−1 − f1)) × C, with f0 = modal class, f−1 = pre-modal, f1 = post-modal.
- If (2f1 − f0 − f2) is zero, the formula becomes meaningless; if any numerator or denominator becomes negative, take
  absolute values: Z = L1 + (|f1 − f0| / (|f1 − f0| + |f1 − f2|)) × i. Where the modal class is other than the one
  containing the maximum frequency (IGNOU also uses it when 2f1 − f0 − f2 = 0): Z = L1 + (f2 / (f0 + f2)) × i.
  (IGNOU pp. 51, 55)
- If the very first class is the modal class, f0 is taken as zero; if the modal class is the last group, f2 is taken as
  zero. These formulas hold good only for distributions with equal class intervals; for unequal class intervals, first
  the class intervals are made equal. (IGNOU p. 51)
- Unlike arithmetic mean and median, the different methods of calculating mode can give different results. (IGNOU p. 54)
- Example (ICAI Example 14.1.10, pp. 14.14–14.15, shortened): modal class 410–429, L1 = 409.50, f1 = 82, f0 = 58, f2 = 65,
  i = 20. Z = 409.50 + ((82 − 58) / (2 × 82 − 58 − 65)) × 20 = **421.21**.
- Notebook check: the CS formula matches notebook p. 4 exactly.

### 8.3 Graphic location of mode (histogram)

Source: IGNOU ECO-07 Unit 12, section 12.4, pp. 58–59

1. Draw a histogram (a partial histogram of the pre-modal, modal and post-modal classes is enough).
2. The top right corners of the highest rectangle (modal class rectangle) and the preceding rectangle are joined by a
   straight line. Similarly, the top left corners of the highest rectangle and the rectangle just on its right are joined
   by a straight line.
3. Draw a perpendicular to x-axis from the point of intersection of these two straight lines.
4. The point where it meets the x-axis gives the value of the mode.

(Notebook: "Histogram = mode.")

### 8.4 Merits of mode

Source: IGNOU ECO-07 Unit 12, section 12.5, p. 62

1. In certain situations mode is the only suitable average, e.g., modal size of garments, modal size of shoes, modal
   wages, modal balance of depositors in a bank, etc.
2. It is used to describe qualitative phenomena (a printing press's impressions rated very sharp, sharp, sharp, blurred,
   sharp: the modal value is sharp).
3. For the preference of consumers' product, the modal preference is regarded.
4. In the case of skewed distribution, mode is the indicator of the point of heaviest concentration.
5. It is very profitably used in market research.
6. Even if one or more classes are open-ended, mode can be used.

### 8.5 Demerits (limitations) of mode

Source: IGNOU ECO-07 Unit 12, section 12.5, p. 62; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.20

1. Too often, there is no modal value. It is a useless measure, when there are more than one mode.
2. It is not capable of further algebraic treatment.
3. It is an ill-defined measure. Therefore, different formulas yield somewhat different answers.
4. It is not based on all the items of the data.
5. The value of the mode is affected significantly by the size of the class-intervals.
6. Although a mode is the value of a variate that occurs most frequently, its frequency does not represent a majority of
   the total frequencies.

ICAI (p. 14.20): Although mode is the most popular measure of central tendency, there are cases when mode remains
undefined. Unlike mean, it has no mathematical property. Mode is also affected by sampling fluctuations.

### 8.6 Uses of mode

Source: IGNOU ECO-07 Unit 12, section 12.7 (Let Us Sum Up), p. 65; IGNOU ECO-07 Unit 13, section 13.6, p. 84

Mode is very useful in situations like finding a modal size of shoes, modal size of garments, modal wages, etc. It is
also used to describe the qualitative phenomenon and to indicate modal preference of consumers for consumer products.
(p. 65) If the purpose is to find the most common or most fashionable item, the mode will be a suitable average. (p. 84)

---

## 9. Geometric mean

### 9.1 Meaning and definition

Source: ICAI Foundation Paper 3, Ch. 14 Unit 1, section 14.1.6, p. 14.15; IGNOU ECO-07 Unit 13, pp. 69–70 and key words p. 86

- **ICAI (p. 14.15):** For a given set of n positive observations, the geometric mean is defined as the n-th root of the
  product of the observations.
- **IGNOU (p. 70):** If there are two items, the square root of their product is the geometric mean; if three items, the
  cube root of the product; if there are 'n' items, its geometric mean is the nth root of the product of those items.
  Geometric mean is an average based on the product of items.
- Key word (IGNOU p. 86): If there are N items in the series, the geometric mean is the Nth root of their product.
- In the situations where we deal with quantities that change over a period of time, we may be interested to know the
  average rate of change. In such cases the simple arithmetic mean is not suitable and we have to resort to the
  geometric mean. (IGNOU p. 69)

### 9.2 Formulas

Source: IGNOU ECO-07 Unit 13, section 13.2, pp. 70–73; ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.15–14.16 and 14.18

- **IS:** GM = ⁿ√(x1 × x2 × … × xn). When the number of items is three or more, the computation is simplified by
  logarithms: log GM = Σ log x / n, so **GM = Antilog (Σ log x / n)**. (IGNOU p. 70; ICAI formulas 14.1.11 and 14.1.13)
- **DS:** **GM = Antilog (Σ f log x / N)**. (IGNOU p. 71; ICAI formula 14.1.12 gives G = (x1^f1 × x2^f2 × … × xn^fn)^(1/N))
- **CS:** **GM = Antilog (Σ f log m / N)**, m = mid-value of the class. (IGNOU p. 71)
- Steps (IGNOU p. 71): (1) convert the values x (or mid-values m) into logarithms; (2) multiply them by the respective
  frequencies and get Σ f log x (or Σ f log m); (3) divide by the total frequency and take the antilogarithm.
- **Weighted GM** = Antilog (Σ w log x / Σw). (IGNOU pp. 72–73; ICAI formula 14.1.21)
- Average rate of growth (IGNOU p. 72): Pn = P0 (1 + r)^n, where P0 is the value at the beginning, Pn the value at the end
  and n the time-span.
- Examples (IGNOU p. 70): GM of 4, 8, 16 = ∛(4 × 8 × 16) = ∛512 = 8. GM of 20, 65, 83, 135 = Antilog ((log 20 + log 65 +
  log 83 + log 135)/4) = Antilog 1.7908 = 61.77. Grouped (IGNOU Illustration 2, pp. 71–72): Σ f log m = 81.9092, N = 68,
  log GM = 1.2045, GM = 16.02.
- Notebook check: notebook GM = Antilog (Σ log x / n) is the IS formula; the sources add the DS and CS forms with f.

### 9.3 Properties of geometric mean

Source: IGNOU ECO-07 Unit 13, section 13.2.3, pp. 73–74; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.16

IGNOU:

1. In a given series, if each item is substituted by geometric mean of the series, the product of the items remains
   unaltered (GM of 4, 8, 16 is 8; 4 × 8 × 16 = 8 × 8 × 8 = 512).
2. The value of geometric mean balances the ratio deviations of the observations from it: if the GM of a and b is G,
   a/G = G/b.
3. It lends itself to algebraic treatment: combined GM = Antilog ((N1 log GM1 + N2 log GM2 + … + Nk log GMk) /
   (N1 + N2 + … + Nk)).
4. As compared to arithmetic mean, the geometric mean is less affected by large items. The geometric mean has bias
   towards small items while arithmetic mean has bias towards large items (for 2, 3, 5, 10, 100: AM = 24, GM = 7.86).

ICAI: (i) logarithm of G is the AM of the logarithms of the observations; (ii) if all the observations are constants,
say K > 0, the GM is also K; (iii) GM of the product of two variables is the product of their GMs; (iv) GM of the ratio
of two variables is the ratio of their GMs.

### 9.4 Merits and uses of geometric mean

Source: ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.20; IGNOU ECO-07 Unit 13, section 13.2.4, p. 74

ICAI: GM and HM, like AM, possess some mathematical properties. They are rigidly defined and based on all the
observations.

Uses (IGNOU):

1. For computing the averages of ratios and percentages, geometric mean is the most suitable average.
2. As it has bias towards lower values, it is particularly useful when a given phenomenon has a limit for lower values
   but no such limit for upper values. For example, price cannot be below zero.
3. In the construction of index numbers, geometric mean is considered to be the best average. It is especially used in
   developing Fisher's Ideal Formula.
4. When large weights are desired to be assigned to small items and small weights to large items, it is a more
   suitable average than arithmetic mean.

### 9.5 Limitations of geometric mean

Source: IGNOU ECO-07 Unit 13, section 13.2.4, p. 74; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.20

1. Even if the single item of the given series is zero, geometric mean will be zero. Hence, it cannot be computed (GM of
   0, 10, 100 = ∛(0 × 10 × 100) = 0).
2. If any of the items is negative, geometric mean does not exist.
3. The computational procedure is difficult especially when the items are very large.
4. Its bias for lower values obstructs its use in the situations where disparities are to be highlighted as in the case
   of income distribution.

ICAI: they (GM and HM) are difficult to comprehend and compute and, as such, have limited applications for the
computation of average rates and ratios and such like things.

---

## 10. Harmonic mean

### 10.1 Meaning and definition

Source: ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.16; IGNOU ECO-07 Unit 13, sections 13.3–13.3.1, pp. 75–76 and key words p. 86

- **ICAI (p. 14.16):** For a given set of non-zero observations, harmonic mean is defined as the reciprocal of the AM of
  the reciprocals of the observations.
- **IGNOU (p. 76):** Harmonic mean is the reciprocal of the arithmetic mean of reciprocals. Key word (p. 86): the
  reciprocal of the arithmetic mean of reciprocals of the individual observations.
- When the total distance is constant and the speed per unit time is given, harmonic mean is a more appropriate measure
  to find out the average speed. If the data is given in terms of articles produced per hour and we want the average time
  per unit, harmonic mean is preferable. (IGNOU pp. 75–76)

### 10.2 Formulas

Source: IGNOU ECO-07 Unit 13, sections 13.3.1–13.3.2, pp. 76–79; ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.16–14.18

- **IS:** **HM = n / Σ(1/x)** = n / (1/x1 + 1/x2 + … + 1/xn). (ICAI formula 14.1.16; IGNOU p. 76)
- **DS:** **HM = N / Σ(f/x)**, i.e. N / Σf(1/x). (ICAI formula 14.1.17; IGNOU p. 77)
- **CS:** **HM = N / Σ(f/m)**, m = mid-value of the class. (IGNOU p. 78)
- Steps (IGNOU p. 77): (1) take the reciprocal of the values of x; (2) multiply the reciprocals by the respective
  frequencies and obtain Σf(1/x); (3) take the ratio of the total frequency to Σf(1/x).
- **Weighted HM** = Σw / Σ(w/x). (IGNOU p. 78; ICAI formula 14.1.22)
- Examples: HM of 4, 6, 10 = 3 / (1/4 + 1/6 + 1/10) = 3 / (0.25 + 0.17 + 0.10) = **5.77** (ICAI Example 14.15, p. 14.17).
  Average speed at 48, 40 and 32 km per hour over the same distance = 3 / (1/48 + 1/40 + 1/32) = 39 km per hour
  (approximately) (IGNOU Illustration 5, p. 76).
- Notebook check: notebook HM = n / Σ(1/x) is the IS formula; the sources add the DS and CS forms with f.

### 10.3 Properties of harmonic mean

Source: IGNOU ECO-07 Unit 13, section 13.3.3, pp. 79–80; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.17

1. If each value of the variate is replaced by harmonic mean, the total of reciprocals of values of the variate remains
   the same.
2. Harmonic mean is the reciprocal of the arithmetic mean of the reciprocals of the individual observations.
3. Like arithmetic mean and geometric mean, it lends itself to further algebraic treatment.
4. Amongst the three means (arithmetic mean, harmonic mean and geometric mean), harmonic mean is the least, i.e.
   AM ≥ GM ≥ HM (for 2, 3, 5, 10, 100: AM 24, GM 7.86, HM 4.39). Harmonic mean has bias towards small items.

ICAI: (i) if all the observations are constants, say k, the HM is also k; (ii) the combined HM of two groups is
(n1 + n2) / (n1/H1 + n2/H2).

### 10.4 Uses and limitations of harmonic mean

Source: IGNOU ECO-07 Unit 13, section 13.3.4, p. 80; ICAI Foundation Paper 3, Ch. 14 Unit 1, p. 14.20

Uses:

1. For the rates and ratios involving speed, time and distance, harmonic mean is used to find out the average speed.
2. For the rates and ratios involving price and quantity (both amount of money spent and the units per rupee are given),
   harmonic mean is used. In general, if reciprocals of items are used in obtaining their combined effect, harmonic mean
   is to be used for averaging them.
3. In a given data set if there are a few large values, the reciprocals will tone down the effect of large numbers.
4. When it is desired to assign greater weight to smaller values and smaller weight to larger values of a variate.

Limitations:

1. It is difficult to compute and understand.
2. It cannot be computed when one or more items are zeros (in such a case HM will be always zero).
3. To assign the largest weight to the smallest item is not always a desirable feature and has a limited scope in the
   analysis of economic data.

Merits (ICAI p. 14.20): like AM, HM possesses some mathematical properties; it is rigidly defined and based on all the
observations.

HM versus AM (IGNOU p. 80): for rates and ratios involving speed, time and distance, if the distance is given, harmonic
mean is preferred; if the time is given, arithmetic mean will be more suitable. In general, if the given ratios are in
the form of x units per y, use harmonic mean when x's are given, and arithmetic mean when y's are given.

### 10.5 Relation between AM, GM and HM

Source: ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.17–14.18 and 14.20; IGNOU ECO-07 Unit 13, p. 80

- For any set of positive observations, **AM ≥ GM ≥ HM**. The equality sign occurs when all the observations are equal.
  (ICAI formula 14.1.19; example: for 6, 8, 12, 36, AM = 15.50, GM = 12, HM = 9.93)
- When all the given items have exactly the same value, then only AM = GM = HM; in such a case median and mode will also
  be equal to this common value. (IGNOU p. 80)
- For two positive numbers a and b, AH = G² (A = (a + b)/2, G = √(ab), H = 2ab/(a + b)). This result holds for only two
  positive observations and not for any set of observations. (ICAI Example 14.1.19, p. 14.20)

---

## 11. Relation between mean, median and mode (empirical relation)

Source: IGNOU ECO-07 Unit 12, section 12.3.4, pp. 55–57 and key words p. 66; ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.15 and 14.23; NCERT Class 11 Statistics for Economics, Ch. 5, p. 70

- In a symmetrical distribution the values of mean, median and mode coincide. (IGNOU p. 55)
- **Positively skewed distribution:** greater concentration in lower values, longer tail on the right hand side. The
  value of the mean is the highest, the value of the mode is the lowest and median lies between mean and mode. The
  distance between mean and median is about one-third the distance between mean and mode. (IGNOU p. 55)
- **Negatively skewed distribution:** greater concentration in higher values, longer tail on the left hand side. The
  mean will be the lowest, the mode will be the highest and median lies about one-third the distance from mean towards
  mode. (IGNOU p. 56)
- The relationship is established by **Karl Pearson**:
  **Mean − Mode = 3 (Mean − Median)**, which gives Mode = Mean − 3 (Mean − Median) = **3 Median − 2 Mean**,
  i.e. in notebook symbols **Z = 3M − 2x̄**. (IGNOU p. 56; ICAI formula 14.1.9A, p. 14.15)
- This is an empirical relationship because this has been observed to be true in most of the moderately skewed data. It
  may not be true in extreme situations. A mathematical proof for it is not possible. Where the mode is ill-defined, its
  value can be obtained empirically by using the above formula. (IGNOU p. 57) ICAI: when it is difficult to compute mode
  from a grouped frequency distribution, we may consider this empirical relationship; it holds for a moderately skewed
  distribution. (p. 14.15)
- The median is always between the arithmetic mean and the mode. (NCERT p. 70)
- Example (ICAI Example 14.11, p. 14.15): mean 55.60, median 52.40 → Mode = 3 × 52.40 − 2 × 55.60 = **46**.
- Notebook check: same formula as notebook p. 4. The notebook uses it as the "easy" way once mean and median are found;
  the sources treat it as approximate (moderately skewed data) and use the direct formula as the usual method.

---

## 12. Comparison and choice of a suitable average

Source: ICAI Foundation Paper 3, Ch. 14 Unit 1, pp. 14.19–14.20 and 14.23–14.24; IGNOU ECO-07 Unit 13, section 13.6, pp. 84–85; NCERT Class 11 Statistics for Economics, Ch. 5, p. 70

**ICAI's general review (pp. 14.19–14.20):**

- **AM:** The best measure of central tendency, usually, is the AM. It is rigidly defined, based on all the observations,
  easy to comprehend, simple to calculate and amenable to mathematical properties. Mean is the stable and highly reliable
  average. The strongest drawback of arithmetic mean is that it is very much affected by extreme observations. In case of
  frequency distribution, mean cannot be advocated for open-end classification.
- **Median:** Like AM, median is also rigidly defined and easy to comprehend and compute. But median is not based on all
  the observations and does not allow itself to mathematical treatment. It is the most appropriate measure of central
  tendency for an open-end classification.
- **Mode:** Although mode is the most popular measure of central tendency, there are cases when mode remains undefined.
  Unlike mean, it has no mathematical property. Mode is also affected by sampling fluctuations.
- **GM and HM:** like AM, possess some mathematical properties. They are rigidly defined and based on all the
  observations. But they are difficult to comprehend and compute and, as such, have limited applications for the
  computation of average rates and ratios and such like things.
- Sampling fluctuations: ICAI's review box first says AM "is very much affected by sampling fluctuations" and median
  "is not much affected", then in the same box: "Mean is least affected by fluctuations of sampling. In fact, Median is
  more affected by sampling fluctuations as compared to AM." IGNOU (Unit 11, p. 35) agrees with the second statement:
  median "is affected more by sampling fluctuations than the value of mean."

**IGNOU 13.6, choice of a suitable average (pp. 84–85):** Examining from the point of view of essential qualities of a
good measure of central tendency, arithmetic mean appears to be the best measure as it possesses the largest number of
these qualities. While making the choice of an average, keep in mind:

1. **The purpose:** equal importance to all items → arithmetic mean; the most common or most fashionable item → mode; to
   locate a position of an item in relation to other items → median; small items to be given a little more importance
   than big items → geometric mean; sufficiently greater weights to smaller values → harmonic mean.
2. **Nature and form of the data set:** skewed distributions → mode or median; open-ended distribution → mode or median;
   J-shaped or reverse J-shaped distribution (price and income distributions) → median; evenly spread data without wide
   variations → arithmetic mean (average cost of production); ratios or percentages → geometric mean; a variable compared
   with another variable which is constant (varying speed with constant distance, varying quantities bought per rupee) →
   harmonic mean.
3. **Amenability to further algebraic treatment:** arithmetic mean is considered to be the best.
4. **Qualitative phenomena** (honesty, beauty, intelligence) → median.
5. **Special purposes:** for calculating trend in time-series analysis, the moving average.

**NCERT conclusion (p. 70):** Arithmetic mean is the most commonly used average. It is simple to calculate and is based on
all the observations. But it is unduly affected by the presence of extreme items. Median is a better summary for such
data. Mode is generally used to describe the qualitative data. Median and mode can be easily computed graphically. In
case of open-ended distribution they can also be easily computed.

---

## Not found in any source

- **Named textbook definitions of an average** (for example by Croxton and Cowden, Clark, or Simpson and Kafka): not in
  ICAI, IGNOU ECO-07 or NCERT. The definitions above are the sources' own.
- **A ready comparison table of mean, median and mode:** none of the three sources has one (ICAI's general review, IGNOU
  13.6 and NCERT's conclusion are prose), so no table was made.
- **Separate "merits" lists for GM and HM:** IGNOU gives only "uses and limitations"; ICAI gives one review sentence
  (section 12). No merits or demerits are given for quartiles.
- **A separate list of "uses of arithmetic mean":** none; section 5.7 collects IGNOU's statements on when the mean is the
  proper average.
- **Step-deviation formula for an individual series** (notebook p. 5, x̄ = A + (Σd'/n) × C): not printed separately in
  either source.
