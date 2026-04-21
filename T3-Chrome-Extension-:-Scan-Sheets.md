> [!IMPORTANT]
> This wiki is migrating to **[wiki.trackandtrace.tools](https://wiki.trackandtrace.tools)**.
> Please visit the new site for the latest documentation.

- [Scan Sheets](#scan-sheets)
  - [Generating a Scan Sheet](#generating-a-scan-sheet)
    - [Selecting transfers](#selecting-transfers)
    - [Output formats](#output-formats)
  - [Using your Scan Sheet](#using-your-scan-sheet)
  - [Scan Sheet color codes](#scan-sheet-color-codes)
    - [Initial state of a Scan Sheet](#initial-state-of-a-scan-sheet)
    - [Scanning in tags](#scanning-in-tags)
    - [Duplicate scanned tags](#duplicate-scanned-tags)
    - [Unexpected scanned tags](#unexpected-scanned-tags)
    - [Example: order with a single missing package](#example-order-with-a-single-missing-package)
  - [Obtaining a scanner for scan sheets](#obtaining-a-scanner-for-scan-sheets)
  - [Scan Sheet Demo](#scan-sheet-demo)
- [Next Steps](#next-steps)

---

## Scan Sheets

T3 can generate an Excel file or Google Sheet populated with all packages from any transfer. Using a bluetooth scanner, scan in the packages in the transfer in any order and get visual feedback on the scanned tag.

### Generating a Scan Sheet

Scan sheets can be generated either from the transfer table button, or from the T3 Reports page:

<img alt="Generating a scan sheet from the transfer table" src="./files/images/t3-chrome-extension/scan-sheet-table-entry.png" width="600px">

*Generating a scan sheet from the transfer table*

<img alt="Generating a scan sheet from T3 Reports" src="./files/images/t3-chrome-extension/scan-sheet-report-view.png" width="600px">

*Generating a scan sheet from T3 Reports*

#### Selecting transfers

You can select any number of incoming, outgoing, or rejected transfers to appear in a single scan sheet.

#### Output formats

A scan sheet has three options for output:

- Generate a Google Sheet (requires signing in to your Google Account)
- Download as an Excel .xlsx file
- Email the Excel .xlsx file to your email

### Using your Scan Sheet

1) **Open your scan sheet in any spreadsheet software.** Click to select the first empty cell in the "Scanned Tags" column.
2) **Scan each Metrc package tag.** The cells will update with color to indicate if that tag is expected or not. Refer to the [Scan Sheet color codes section below](#scan-sheet-color-codes) to learn what different cell colors mean.
3) **Once finished scanning, review your scan sheet**.
   - If all colored cells are green, you have successfully scanned in the entire order with no extra or missing packages.
   - If any colored cells are red, yellow, or orange, there is a problem. Inspect the list of scanned tags to determine which tags are missing, duplicated, or extra.

### Scan Sheet color codes

Scan sheets use colored cells to visually indicate how the scanned tags match the expected list of transfer tags.

- **Green**: tag matched exactly once
- **Yellow**: tag was scanned twice
- **Orange**: tag is not present in the order
- **Red**: tag is missing

#### Initial state of a Scan Sheet

When you open a scan sheet for the first time, all Package Tag cells will be red, indicating they have not been scanned.

<img alt="Initial state of a Scan Sheet" src="./files/images/t3-chrome-extension/scan-sheet-initial.png" width="600px">

*Initial state of a Scan Sheet*

#### Scanning in tags

As you scan in matching tags, the corresponding cells will begin to turn green if they match. You can scan in tags in any order.

<img alt="Scanning in tags" src="./files/images/t3-chrome-extension/scan-sheet-success-scans.png" width="600px">

*Scanning in tags*

#### Duplicate scanned tags

If you scan a tag more than once, all the matching cells will turn yellow. Delete the duplicate scan and continue on to the next package.

<img alt="Duplicate scanned tags" src="./files/images/t3-chrome-extension/scan-sheet-duplicate-scans.png" width="600px">

*Duplicate scanned tags*

#### Unexpected scanned tags

If you scan a tag that does not appear anywhere in the scan sheet, the cell will turn orange.

<img alt="Duplicate scanned tags" src="./files/images/t3-chrome-extension/scan-sheet-nonmatching-scan.png" width="600px">

*Unexpected scanned tags*

#### Example: order with a single missing package

The following screenshot shows a scan sheet with two orders after all scanning is completed. There is a single missing package, and the scan sheet immediately identifies which package is missing.

<img alt="Scan sheet missing package" src="./files/images/t3-chrome-extension/scan-sheet-completed.png" width="600px">

*Scan sheet missing package*

### Obtaining a scanner for scan sheets

Scan sheets are designed to use HID barcode scanners (such as [this one](https://www.amazon.com/NETUM-Bluetooth-Wireless-Handheld-NT-1228BC/dp/B07CBRTWS5)) to scan in Metrc package tags in transfers.

When you connect the HID scanner to your computer or phone, it will register as a keyboard. When scanning a Metrc tag, the scanner will type out the tag contents and move to the cell below it.

### Scan Sheet Demo

[<img alt="T3 Scan Sheet" src="https://img.youtube.com/vi/wUo7-ok5ZLA/0.jpg" width="600px">](https://www.youtube.com/watch?v=wUo7-ok5ZLA)

[*Demo of T3 Scan Sheet*](https://www.youtube.com/watch?v=wUo7-ok5ZLA)

---

## Next Steps

- Learn more about [T3+ Chrome Extension features](./T3-Chrome-Extension-:-T3+-Features)
- Install the [T3 Chrome Extension](https://trackandtrace.tools/extension)
- [Start your free 30-day T3+ trial](https://dash.trackandtrace.tools)

<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Chrome Extension : Scan Sheets">
