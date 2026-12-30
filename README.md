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

## Important

Displayed transactions, association rules, chart values, and revenue opportunities are illustrative demo data. No POS data, trained model, backend API, or campaign experiment is connected. Replace `js/data.js` with results computed from your cleaned transaction data before reporting findings.