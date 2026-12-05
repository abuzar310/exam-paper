# Corporate Accounting thumbnails: six art prompts (task for Codex, 5 Dec 2026)

The first set (PR #25, flashy painted posters with text) was rejected: he wants **classic and simple, not flashy**,
like the Business Letters thumbnail (`tools/youtube/thumbs/english-4-business-letters-6-types.jpg`, art in
`tools/youtube/thumbs/art/english-4-business-letters-6-types.png`). So this time Codex makes **only the pictures,
with no text in them**; the title panel is added afterwards by `tools/youtube/thumbs2.js`.

## What to do

1. Work on branch `claude/inspiring-brown-95x7a0` (not `main`).
2. Look at `tools/youtube/thumbs/art/english-4-business-letters-6-types.png` first: match its calm, classic look.
3. Generate one image per prompt below with your image tool, using the prompt text as it is.
4. Look at every image. There must be **no text, letters or numbers anywhere** in it (not on papers, signs, books
   or certificates). If there is, generate again.
5. Save each as **PNG, 1024 × 1024**, with these names:

   | # | File |
   |---|---|
   | 1 | `tools/youtube/thumbs/art/corporate-accounting-1-underwriting.png` |
   | 2 | `tools/youtube/thumbs/art/corporate-accounting-2-profit-prior-to-incorporation.png` |
   | 3 | `tools/youtube/thumbs/art/corporate-accounting-3-goodwill.png` |
   | 4 | `tools/youtube/thumbs/art/corporate-accounting-4-valuation-of-shares.png` |
   | 5 | `tools/youtube/thumbs/art/corporate-accounting-5-final-accounts.png` |
   | 6 | `tools/youtube/thumbs/art/corporate-accounting-6-liquidation.png` |

6. Add only these six files. Do not change any other file (do not touch the JPGs in `tools/youtube/thumbs/`).
7. Open one pull request **into `claude/inspiring-brown-95x7a0`**, titled
   "Corporate Accounting thumbnail art (classic, 6)".

## The prompts

### 1 · Underwriting

```
Square 1024x1024 illustration in a classic mid-century Indian style: gouache and ink, warm muted colours (cream, ochre, deep blue, brick red), soft daylight, calm and simple, clean shapes, gentle shading, like an old Indian textbook or vintage poster. Scene: an underwriter in a white shirt and blue waistcoat sits at a wooden desk and calmly signs a large blank share certificate with a fountain pen; a neat stack of blank certificates and an inkpot beside him; through the window behind, an old Bombay stone building. Keep the main subject in the centre and right; the left fifth is plain background. No text, letters or numbers anywhere, no logos, no watermark.
```

### 2 · Profit prior to incorporation

```
Square 1024x1024 illustration in a classic mid-century Indian style: gouache and ink, warm muted colours (cream, ochre, deep blue, brick red), soft daylight, calm and simple, clean shapes, gentle shading, like an old Indian textbook or vintage poster. Scene: an accountant at a wooden desk draws one straight line with a ruler across an open ledger, dividing the page into two parts; a plain wall calendar without numbers and a small brass table clock on the desk; a window with soft morning light. Keep the main subject in the centre and right; the left fifth is plain background. No text, letters or numbers anywhere, no logos, no watermark.
```

### 3 · Goodwill

```
Square 1024x1024 illustration in a classic mid-century Indian style: gouache and ink, warm muted colours (cream, ochre, deep blue, brick red), soft evening light, calm and simple, clean shapes, gentle shading, like an old Indian textbook or vintage poster. Scene: a small, well-kept Indian shop with a striped awning; a smiling shopkeeper greets a regular customer at the counter while a few loyal customers wait politely; a blank signboard. Keep the main subject in the centre and right; the left fifth is plain background. No text, letters or numbers anywhere, no logos, no watermark.
```

### 4 · Valuation of shares

```
Square 1024x1024 illustration in a classic mid-century Indian style: gouache and ink, warm muted colours (cream, ochre, deep blue, brick red), soft daylight, calm and simple, clean shapes, gentle shading, like an old Indian textbook or vintage poster. Scene: an elderly accountant with round spectacles weighs a single blank share certificate on a brass balance scale at his desk, a small pile of plain coins on the other pan, an open ledger beside him. Keep the main subject in the centre and right; the left fifth is plain background. No text, letters or numbers anywhere, no logos, no watermark.
```

### 5 · Final accounts

```
Square 1024x1024 illustration in a classic mid-century Indian style: gouache and ink, warm muted colours (cream, ochre, deep blue, brick red), soft lamp light, calm and simple, clean shapes, gentle shading, like an old Indian textbook or vintage poster. Scene: an accountant writes carefully at a tidy desk with two large ledgers open side by side, a small brass balance scale standing perfectly level between them, a fountain pen, a blotter and a desk lamp. Keep the main subject in the centre and right; the left fifth is plain background. No text, letters or numbers anywhere, no logos, no watermark.
```

### 6 · Liquidation

```
Square 1024x1024 illustration in a classic mid-century Indian style: gouache and ink, muted colours (grey-blue, ochre, cream, brick red), soft overcast light, calm and simple, clean shapes, gentle shading, like an old Indian textbook or vintage poster. Scene: a quiet closed factory gate with a padlock; in front of it a calm official in a long coat sits at a small table with a cash box and a file, paying a short, orderly line of people one by one. Keep the main subject in the centre and right; the left fifth is plain background. No text, letters or numbers anywhere, no logos, no watermark.
```
