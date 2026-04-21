> [!IMPORTANT]
> This wiki is migrating to **[wiki.trackandtrace.tools](https://wiki.trackandtrace.tools)**.
> Please visit the new site for the latest documentation.

# Retail ID QR Code Labels from CSV

This tutorial covers how to generate printable QR code labels from a downloaded CSV file using the T3 Label Studio.

---

## Step 1: Download Your CSV

Export or download a CSV file containing the data you want to encode in QR codes. Your CSV should have a column with the values to be encoded (e.g., `Unit Code`).

[Download demo CSV](./files/csv/1A4000000000000000012345-r0-demo.csv)

  <img alt="CSV file with retail ID data" src="./files/images/labels/retail-id/retail-id-csv-data.png" width="600px">

  *Example CSV with Unit Code column*

---

## Step 2: Select a Template

Open the T3 Label Studio and click the **TEMPLATE** tab. Search for and select a thermal label template that matches your label size (e.g., `2x1 thermal labels`).

  <img alt="Selecting a 2x1 thermal label template" src="./files/images/labels/retail-id/retail-id-template.png" width="600px">

  *Selecting a 2x1 thermal label template*

---

## Step 3: Select a Layout

Click the **LAYOUT** tab. Search for `Retail ID CSV QR Code` in the starter layout dropdown and select it.

  <img alt="Selecting the Retail ID CSV QR Code layout" src="./files/images/labels/retail-id/retail-id-layout.png" width="600px">

  *Selecting the Retail ID CSV QR Code layout*

---

## Step 4: Load CSV Data

1. Click the **LABEL DATA** tab
2. Select **Load data from CSV** from the data source dropdown
3. Click the **LOAD CSV LABEL DATA** button
4. Select your CSV file

  <img alt="Loading CSV data" src="./files/images/labels/retail-id/retail-id-csv-select.png" width="600px">

  *Loading data from CSV*

---

## Step 5: Generate Labels

After loading your CSV, the labels will automatically generate. Each row in your CSV produces one QR code label.

  <img alt="Generated QR code labels" src="./files/images/labels/retail-id/retail-id-final.png" width="600px">

  *Generated QR code labels from CSV data*

Click **DOWNLOAD PDF** to save the label PDF, or **VIEW IN NEW TAB** to preview before printing.

---

## Sample Files

- [Demo CSV](./files/csv/1A4000000000000000012345-r0-demo.csv)
- [Final PDF](./files/pdf/retail-id/t3-retail-id-final.pdf)

---

## Next Steps

- [Learn to print your label PDFs](./T3-Labels-:-Printing-Label-PDFs)
- [Create custom label layouts](./T3-Labels-:-Generating-Label-PDFs)


<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Labels Retail ID">
