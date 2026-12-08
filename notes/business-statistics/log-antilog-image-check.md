# Log and antilog images checked against the PDF

The two generated images (log table, antilog table) were compared with `log-and-antilog.pdf`, cell by cell: every heading, row label, table entry (columns 0 to 9) and mean difference (MD 1 to 9). Checked 2026-12-08.

Corrected images: `log-table-corrected.png`, `antilog-table-corrected.png` (same design as the generated images; only the wrong cells were redrawn).

## Summary

- **Wording:** the titles (LOGARITHMS, ANTI-LOGARITHMS), the column headings, "Mean Differences" and "Degrees" are the same as the PDF. One row label was wrong: in the antilog image the row **.39** was printed as **.29**. Fixed.
- **Log image:** 131 cells differ from the PDF (69 table entries and 55 mean differences where the PDF is right, plus 7 cells where the PDF itself is misprinted).
- **Antilog image:** 67 differences (19 table entries and 35 mean differences where the PDF is right, 12 cells where the PDF itself is misprinted, and the .39 label).
- **The PDF has its own printing mistakes:** 84 table entries are wrong in the PDF (checked against the exact value of log and antilog). The worst: in the antilog table, column 0 of rows .68 to .99 repeats the column 1 value. The generated images copied 65 of these mistakes. The corrected images have the right value everywhere.

In the lists below, "col 0" to "col 9" are the table entries and "MD 1" to "MD 9" are the mean-difference columns.

## Log image: cells that differed from the PDF (PDF right)

| Row | Column | Image had | PDF (now in the image) |
| --- | --- | --- | --- |
| 10 | col 2 | 0085 | 0086 |
| 12 | col 7 | 1033 | 1038 |
| 17 | col 2 | 2303 | 2355 |
| 17 | col 3 | 2825 | 2380 |
| 17 | col 6 | 2457 | 2455 |
| 17 | col 7 | 2283 | 2480 |
| 17 | col 8 | 2343 | 2504 |
| 19 | col 3 | 2855 | 2856 |
| 23 | col 1 | 3635 | 3636 |
| 23 | col 8 | 3765 | 3766 |
| 24 | col 2 | 3839 | 3838 |
| 25 | col 6 | 4080 | 4082 |
| 25 | MD 5 | 8 | 9 |
| 25 | MD 7 | 11 | 12 |
| 26 | col 1 | 4165 | 4166 |
| 27 | col 4 | 4376 | 4378 |
| 27 | MD 8 | 12 | 13 |
| 29 | col 0 | 4524 | 4624 |
| 29 | col 2 | 4554 | 4654 |
| 29 | col 3 | 4569 | 4669 |
| 29 | col 4 | 4583 | 4683 |
| 29 | col 5 | 4603 | 4698 |
| 33 | MD 8 | 11 | 10 |
| 34 | col 4 | 5365 | 5366 |
| 34 | MD 9 | 12 | 11 |
| 36 | col 0 | 5565 | 5563 |
| 36 | col 8 | 5558 | 5658 |
| 36 | col 9 | 5570 | 5670 |
| 37 | col 0 | 5526 | 5682 |
| 37 | col 1 | 5564 | 5694 |
| 39 | col 3 | 5943 | 5944 |
| 39 | col 5 | 5965 | 5966 |
| 40 | MD 8 | 8 | 9 |
| 42 | col 1 | 6242 | 6243 |
| 44 | col 1 | 6445 | 6444 |
| 47 | MD 6 | 6 | 5 |
| 47 | MD 7 | 7 | 6 |
| 48 | col 6 | 6867 | 6866 |
| 48 | col 7 | 6876 | 6875 |
| 48 | col 8 | 6885 | 6884 |
| 49 | col 3 | 6929 | 6928 |
| 49 | col 4 | 6938 | 6937 |
| 49 | col 6 | 6956 | 6955 |
| 49 | col 9 | 6931 | 6981 |
| 50 | MD 8 | 6 | 7 |
| 50 | MD 9 | 9 | 8 |
| 51 | col 5 | 7128 | 7118 |
| 51 | MD 9 | 9 | 8 |
| 52 | col 1 | 7163 | 7168 |
| 52 | col 7 | 7216 | 7218 |
| 52 | col 8 | 7223 | 7226 |
| 53 | col 8 | 7303 | 7308 |
| 53 | MD 7 | 5 | 6 |
| 54 | col 7 | 7386 | 7380 |
| 54 | col 8 | 7338 | 7388 |
| 54 | MD 6 | 6 | 5 |
| 54 | MD 7 | 5 | 6 |
| 55 | col 4 | 7433 | 7435 |
| 56 | MD 6 | 4 | 5 |
| 57 | col 4 | 7569 | 7589 |
| 57 | MD 6 | 4 | 5 |
| 58 | col 6 | 7664 | 7679 |
| 58 | col 8 | 7689 | 7694 |
| 58 | MD 2 | 2 | 1 |
| 59 | MD 2 | 2 | 1 |
| 60 | MD 9 | 7 | 6 |
| 61 | MD 5 | 3 | 4 |
| 62 | col 5 | 7999 | 7959 |
| 62 | MD 8 | 5 | 6 |
| 64 | MD 7 | 4 | 5 |
| 65 | MD 7 | 4 | 5 |
| 66 | MD 7 | 4 | 5 |
| 67 | MD 7 | 4 | 5 |
| 68 | MD 9 | 5 | 6 |
| 70 | MD 4 | 3 | 2 |
| 71 | MD 6 | 3 | 4 |
| 77 | MD 7 | 3 | 4 |
| 78 | MD 7 | 3 | 4 |
| 79 | col 0 | 8977 | 8976 |
| 79 | MD 7 | 3 | 4 |
| 80 | MD 7 | 3 | 4 |
| 81 | MD 7 | 3 | 4 |
| 82 | col 6 | 9167 | 9170 |
| 82 | col 7 | 9172 | 9175 |
| 82 | col 8 | 9178 | 9180 |
| 82 | col 9 | 9183 | 9186 |
| 82 | MD 7 | 3 | 4 |
| 83 | MD 7 | 3 | 4 |
| 84 | MD 7 | 3 | 4 |
| 85 | MD 7 | 3 | 4 |
| 85 | MD 9 | 4 | 5 |
| 86 | MD 7 | 3 | 4 |
| 86 | MD 9 | 4 | 5 |
| 87 | MD 1 | 1 | 0 |
| 87 | MD 3 | 2 | 1 |
| 87 | MD 8 | 3 | 4 |
| 88 | MD 8 | 3 | 4 |
| 89 | MD 8 | 3 | 4 |
| 90 | MD 8 | 3 | 4 |
| 91 | MD 8 | 3 | 4 |
| 92 | MD 8 | 3 | 4 |
| 93 | col 1 | 9690 | 9689 |
| 93 | col 8 | 9922 | 9722 |
| 93 | MD 8 | 3 | 4 |
| 94 | col 3 | 9785 | 9745 |
| 94 | col 4 | 9758 | 9750 |
| 94 | MD 8 | 3 | 4 |
| 95 | col 5 | 9799 | 9800 |
| 95 | col 6 | 9804 | 9805 |
| 95 | col 7 | 9309 | 9809 |
| 95 | col 8 | 9813 | 9814 |
| 95 | MD 8 | 3 | 4 |
| 96 | MD 8 | 3 | 4 |
| 97 | col 3 | 9781 | 9881 |
| 97 | col 4 | 9881 | 9886 |
| 97 | col 5 | 9886 | 9890 |
| 97 | col 6 | 9890 | 9894 |
| 97 | col 8 | 9899 | 9903 |
| 97 | col 9 | 9903 | 9908 |
| 97 | MD 8 | 3 | 4 |
| 98 | MD 6 | 2 | 3 |
| 98 | MD 8 | 3 | 4 |
| 99 | col 1 | 9960 | 9961 |
| 99 | col 9 | 9995 | 9996 |

## Antilog image: cells that differed from the PDF (PDF right)

| Row | Column | Image had | PDF (now in the image) |
| --- | --- | --- | --- |
| .04 | MD 2 | 0 | 1 |
| .06 | col 4 | 1158 | 1159 |
| .12 | col 5 | 1333 | 1334 |
| .13 | MD 8 | 2 | 3 |
| .17 | col 1 | 1488 | 1483 |
| .22 | col 9 | 1684 | 1694 |
| .30 | MD 7 | 4 | 3 |
| .31 | MD 5 | 3 | 2 |
| .32 | col 2 | 2639 | 2099 |
| .34 | MD 1 | 0 | 1 |
| .34 | MD 3 | 1 | 2 |
| .34 | MD 7 | 3 | 4 |
| .34 | MD 9 | 4 | 5 |
| .39 | MD 8 | 4 | 5 |
| .42 | MD 4 | 3 | 2 |
| .48 | MD 5 | 3 | 4 |
| .48 | MD 8 | 5 | 6 |
| .49 | MD 5 | 3 | 4 |
| .49 | MD 8 | 5 | 6 |
| .50 | MD 2 | 2 | 1 |
| .50 | MD 6 | 5 | 4 |
| .52 | col 6 | 3365 | 3357 |
| .53 | col 3 | 3411 | 3412 |
| .53 | MD 7 | 5 | 6 |
| .58 | MD 5 | 5 | 4 |
| .62 | col 2 | 4198 | 4188 |
| .65 | MD 8 | 9 | 8 |
| .66 | col 9 | 4676 | 4667 |
| .69 | MD 9 | 11 | 10 |
| .71 | col 6 | 5202 | 5200 |
| .71 | MD 7 | 9 | 8 |
| .72 | col 6 | 5323 | 5321 |
| .73 | col 5 | 5443 | 5433 |
| .73 | col 6 | 5455 | 5445 |
| .73 | MD 9 | 12 | 11 |
| .74 | col 5 | 5569 | 5559 |
| .76 | MD 8 | 10 | 11 |
| .78 | col 2 | 6653 | 6053 |
| .78 | MD 4 | 5 | 6 |
| .78 | MD 6 | 9 | 8 |
| .82 | col 6 | 6689 | 6699 |
| .82 | MD 8 | 13 | 12 |
| .83 | col 3 | 6008 | 6808 |
| .83 | MD 9 | 15 | 14 |
| .84 | MD 5 | 9 | 8 |
| .85 | MD 5 | 9 | 8 |
| .86 | MD 5 | 9 | 8 |
| .88 | MD 7 | 13 | 12 |
| .89 | MD 8 | 15 | 14 |
| .91 | MD 5 | 10 | 9 |
| .92 | MD 9 | 18 | 17 |
| .97 | col 7 | 9464 | 9484 |
| .97 | MD 7 | 16 | 15 |
| .98 | col 6 | 9663 | 9683 |
| .39 | row label | .29 | .39 |

## Places where the PDF itself is wrong

### The image differed from the PDF here too

| Table | Row | Column | Image had | PDF prints | Correct value (now in the image) |
| --- | --- | --- | --- | --- | --- |
| Log | 11 | col 1 | 0453 | 4053 | 0453 (the image was already right) |
| Log | 43 | col 1 | 6345 | 6045 | 6345 (the image was already right) |
| Log | 85 | col 4 | 9315 | 93115 | 9315 (the image was already right) |
| Log | 86 | col 6 | 9375 | 3975 | 9375 (the image was already right) |
| Log | 29 | col 1 | 4538 | 4638 | 4639 |
| Log | 49 | col 5 | 6947 | 6944 | 6946 |
| Log | 97 | col 7 | 9894 | 9900 | 9899 |
| Antilog | .03 | col 8 | 1091 | 1094 | 1091 (the image was already right) |
| Antilog | .22 | col 8 | 1690 | 1790 | 1690 (the image was already right) |
| Antilog | .57 | col 1 | 3724 | 3754 | 3724 (the image was already right) |
| Antilog | .78 | col 7 | 6124 | 5124 | 6124 (the image was already right) |
| Antilog | .88 | col 6 | 7691 | 7619 | 7691 (the image was already right) |
| Antilog | .53 | col 2 | 3503 | 3504 | 3404 |
| Antilog | .66 | col 8 | 4566 | 4556 | 4656 |
| Antilog | .73 | col 7 | 5467 | 5158 | 5458 |
| Antilog | .75 | col 0 | 5636 | 5336 | 5623 |
| Antilog | .80 | col 5 | 6358 | 6338 | 6383 |
| Antilog | .93 | col 5 | 8609 | 8640 | 8610 |
| Antilog | .97 | col 6 | 9163 | 9162 | 9462 |

### The image copied the PDF's mistake

| Table | Row | Column | PDF and image had | Correct value (now in the image) |
| --- | --- | --- | --- | --- |
| Log | 25 | col 5 | 4063 | 4065 |
| Log | 27 | col 2 | 4340 | 4346 |
| Log | 36 | col 1 | 5576 | 5575 |
| Log | 41 | col 7 | 6301 | 6201 |
| Log | 50 | col 9 | 7062 | 7067 |
| Log | 55 | col 0 | 7407 | 7404 |
| Log | 56 | col 6 | 7529 | 7528 |
| Log | 63 | col 0 | 7999 | 7993 |
| Log | 67 | col 2 | 8272 | 8274 |
| Log | 84 | col 0 | 9242 | 9243 |
| Antilog | .30 | col 9 | 2137 | 2037 |
| Antilog | .37 | col 1 | 2351 | 2350 |
| Antilog | .57 | col 6 | 3667 | 3767 |
| Antilog | .59 | col 3 | 3817 | 3917 |
| Antilog | .59 | col 4 | 3826 | 3926 |
| Antilog | .61 | col 1 | 4093 | 4083 |
| Antilog | .61 | col 2 | 4903 | 4093 |
| Antilog | .65 | col 4 | 4580 | 4508 |
| Antilog | .67 | col 7 | 4755 | 4753 |
| Antilog | .68 | col 0 | 4797 | 4786 |
| Antilog | .69 | col 0 | 4909 | 4898 |
| Antilog | .70 | col 0 | 5023 | 5012 |
| Antilog | .71 | col 0 | 5140 | 5129 |
| Antilog | .71 | col 4 | 5476 | 5176 |
| Antilog | .72 | col 0 | 5260 | 5248 |
| Antilog | .73 | col 0 | 5383 | 5370 |
| Antilog | .74 | col 0 | 5508 | 5495 |
| Antilog | .75 | col 9 | 5740 | 5741 |
| Antilog | .76 | col 0 | 5768 | 5754 |
| Antilog | .76 | col 5 | 5921 | 5821 |
| Antilog | .76 | col 7 | 5845 | 5848 |
| Antilog | .77 | col 0 | 5902 | 5888 |
| Antilog | .78 | col 0 | 6032 | 6026 |
| Antilog | .79 | col 0 | 6180 | 6166 |
| Antilog | .79 | col 2 | 5194 | 6194 |
| Antilog | .80 | col 0 | 6324 | 6310 |
| Antilog | .80 | col 1 | 6354 | 6324 |
| Antilog | .81 | col 0 | 6471 | 6457 |
| Antilog | .82 | col 0 | 6622 | 6607 |
| Antilog | .83 | col 0 | 6776 | 6761 |
| Antilog | .83 | col 1 | 6772 | 6776 |
| Antilog | .83 | col 5 | 6889 | 6839 |
| Antilog | .83 | col 7 | 6471 | 6871 |
| Antilog | .84 | col 0 | 6934 | 6918 |
| Antilog | .84 | col 4 | 6983 | 6982 |
| Antilog | .85 | col 0 | 7096 | 7079 |
| Antilog | .86 | col 0 | 7261 | 7244 |
| Antilog | .87 | col 0 | 7430 | 7413 |
| Antilog | .88 | col 0 | 7603 | 7586 |
| Antilog | .89 | col 0 | 7780 | 7762 |
| Antilog | .90 | col 0 | 7962 | 7943 |
| Antilog | .91 | col 0 | 8147 | 8128 |
| Antilog | .92 | col 0 | 8337 | 8318 |
| Antilog | .93 | col 0 | 8531 | 8511 |
| Antilog | .94 | col 0 | 8730 | 8710 |
| Antilog | .95 | col 0 | 8933 | 8913 |
| Antilog | .95 | col 3 | 8970 | 8974 |
| Antilog | .96 | col 0 | 9141 | 9120 |
| Antilog | .96 | col 2 | 9462 | 9162 |
| Antilog | .96 | col 3 | 9138 | 9183 |
| Antilog | .97 | col 0 | 9354 | 9333 |
| Antilog | .97 | col 2 | 9375 | 9376 |
| Antilog | .98 | col 0 | 9572 | 9550 |
| Antilog | .98 | col 5 | 9861 | 9661 |
| Antilog | .99 | col 0 | 9795 | 9772 |

## How it was checked

Every cell of both images and of the PDF scan was read by OCR, compared with the exact values (log₁₀ and 10ˣ rounded to 4 figures), and every disagreement (about 520 cells) was looked at by eye: the PDF cell next to the image cell. After the fix, every cell of the corrected images was read again and the redrawn cells were looked at again. Nothing outside the corrected cells was changed. Mean differences follow the PDF (they vary slightly between printed tables, so they were not "corrected").
