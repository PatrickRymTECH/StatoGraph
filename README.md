# StatoGraph

A small Python desktop app that turns a CSV file into a **bar or pie chart**. Open a file, pick the columns, click Draw, with no plotting code needed.

`Python` `pandas` `matplotlib` `tkinter`

## How it works

1. Click **Open CSV…** and choose a file. StatoGraph reports how many rows it read.
2. Choose **Bar** or **Pie**.
3. Pick a **Categories** column (any column) and a **Values** column: either a numeric column, which is summed per category, or **(count rows)**, which counts each category.
4. Click **Draw**. The chart appears in the window. Use the toolbar below it to zoom or save it as a PNG.

Bar charts are sorted largest first, and pie charts show percentages. Problems such as an empty file or data that can't be plotted show an error dialog instead of a traceback.

## Run it

Needs Python 3.9+ (with `tkinter`, which ships with most Python installs).

```sh
pip install -r requirements.txt
python statograph.py
```

## Example

Given `expenses.csv`:

```text
category,amount
food,10
rent,50
food,5
```

Open it, choose **Bar**, set Categories to `category` and Values to `amount`, then click **Draw**. The chart shows rent at 50 and food at 15.

## Ideas for next

- Line and scatter charts
- Command-line arguments to open a file directly
