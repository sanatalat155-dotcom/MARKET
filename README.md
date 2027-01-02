# Basketwise — VS Code Project

This is a static HTML/CSS/JavaScript dashboard. HTML is a page, not a program for Code Runner. Do not use the Run Code button or the Code Runner shortcut on index.html.

## Open the dashboard

**Option 1 — Live Server in VS Code**
1. In VS Code, open the extracted `basketwise-vscode` folder.
2. If needed, install the **Live Server** extension by Ritwick Dey.
3. Right-click `index.html` and choose **Open with Live Server**, or select **Go Live** in the VS Code status bar. The page opens in your browser.

**Option 2 — Open in a browser**
In File Explorer, double-click `index.html`. No extension or package installation is required.

## Files

- `index.html` — page structure and dashboard sections.
- `css/styles.css` — layout, typography, colors, and responsive styles.
- `js/data.js` — illustrative product-association sample data.
- `js/app.js` — navigation, filters, rule calculations, and CSV export.
- `PROJECT-BRIEF.md` — project scope, metrics, architecture, and 10-day plan.

## Benchmark Results

Evaluated on **20,610 transactions** across **4,195 unique items**, producing **2,313 FDR-significant rules**.

| Algorithm | Min Support | Frequent Itemsets | Runtime (s) | Peak Memory (MB) |
| :--- | :---: | :---: | :---: | :---: |
| Apriori | 0.020 | 353 | 1.6962 | 2,254.8996 |
| FP-Growth | 0.020 | 353 | 8.5572 | 49.4630 |
| Apriori | 0.015 | 659 | 4.1952 | 6,038.6027 |
| FP-Growth | 0.015 | 659 | 15.1416 | 70.9041 |
| Apriori | 0.010 | 1,739 | 57.1509 | 17,965.2769 |
| FP-Growth | 0.010 | 1,739 | 30.2070 | 102.2331 |

### Key Takeaways
- **Memory scalability:** FP-Growth reduced peak memory by **~98–99%** across all thresholds (102.2 MB vs. 17,965.3 MB at `min_support = 0.010`).
- **Runtime crossover:** Apriori finished faster at sparser thresholds (`0.020` and `0.015`), whereas FP-Growth was **1.89× faster** at `0.010` (30.21s vs. 57.15s) as candidate generation scaled poorly.
- - **Bundle Revenue & Profit Simulator:** Translates rule metrics (support, confidence, lift) across 20,610 transactions into estimated net price, gross bundle revenue, and incremental lift revenue in ₹.
