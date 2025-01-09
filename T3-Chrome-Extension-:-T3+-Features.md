- [T3 Chrome Extension T3+ Features](#t3-chrome-extension-t3-features)
  - [Unrestricted Tools](#unrestricted-tools)
  - [Report Generation](#report-generation)
  - [Scan Sheets](#scan-sheets)
  - [Metrc History Explorer](#metrc-history-explorer)
  - [Package Graph](#package-graph)
  - [Cultivation Tools](#cultivation-tools)
  - [Package Tools](#package-tools)
- [Next Steps](#next-steps)

## T3 Chrome Extension T3+ Features 

### Unrestricted Tools

The following primary tools have their limits removed with T3+:
- [CSV Form Fill](./T3-Chrome-Extension-:-Primary-Features#csv-form-fill)
- [Label Printing](./T3-Chrome-Extension-:-Primary-Features#label-printing)
- [Transfer Tools](./T3-Chrome-Extension-:-Primary-Features#transfer-tools)

### Report Generation

T3+ includes access to the T3 Chrome Extension report generation tool. This tool allows you to instantly generate advanced reports or complete dumps of your Metrc data and export them in a convenient format. 

Reports give you a very high level of customization:
- Select which columns to export
- Smart filters such as planted/packaged date, wholesale transfers, active/inactive objects, transfer ETA, etc
- Export multiple licenses together
- Export multiple reports at once, merged into a single sheet when possible

Once your report is generated, the following outputs are available:
- CSV direct download
- XSLX
  - Direct download
  - Emailed directly to you
- Export to Google Sheets (requires Google Sign-In)

<img alt="T3 report tool" src="./images/t3-chrome-extension/reports.png" width="600px">

*T3 report tool*

The following reports are supported:
- **Quickview Reports** give high-level counts of items across a license. Select multiple dimensions to analyze (packages/locations, plants/strains, etc)

  <img alt="T3 quickview report" src="./images/t3-chrome-extension/quickview-report.png" width="600px">

  *T3 quickview report of items/packages*
  
  - **Packages quickview**, with the following slices:
    - License
    - Item
    - Location
    - Packaged Date
  - **Plants quickview**, with the following slices: 
    - License
    - Strain
    - Growth Phase
    - Location
    - Planted Date
    - Vegetative Date
    - Flowering Date
  - **Plant Batch quickview**, with the following slices:
    - License
    - Strain
    - Location
    - Planted Date
- **Catalog reports** allow you to fully dump entire sets of data, including only the fields you actually need. All catalog reports allow you to load data from *multiple licenses*, all into the same report.

  <img alt="T3 catalog report" src="./images/t3-chrome-extension/catalog-report.png" width="600px">

  *T3 catalog report of harvests*

  - **Packages**, with the following filters:
    - Active/inactive/intransit
    - Packaged date
    - Is production batch?
  - **Plant Batches**
    - Active/inactive
    - Planted date
  - **Plants**
    - Vegetative/flowering/inactive
    - Planted date
  - **Incoming Transfers**
    - Active/inactive
    - Is wholesale?
    - ETA
  - **Outgoing Transfers**
    - Active/inactive/rejected
    - Is wholesale?
    - ETA
  - **Tags**
    - Plant/package
    - Available/used/voided
  - **Harvests**
    - Active/inactive
    - Harvest date
- **Advanced Reports** are sophisticated reports that extract important compliance information and business activity at a glance.
  
  <img alt="T3 incoming manifest report" src="./images/t3-chrome-extension/manifest-report.png" width="600px">

  *T3 incoming manifest report*
  
  - **Point-in-time inventory** displays all active packages on a certain date, to account for Metrc's broken PIT report. 
  - **Incoming Transfer Manifests** displays full transfer and package data for all incoming transfers. Filters include:
    - Active/inactive
    - Is wholesale?
    - ETA
  - **Outgoing Transfer Manifests** displays full transfer and package data for all outgoing transfers. Filters include:
    - Active/inactive/rejected
    - Is wholesale?
    - ETD
  - **Straggler Inventory** finds old and empty inventory. Filters include:
    - Quantity limits
    - Last modified date
    - Packaged date
  - **Employee Activity** combs through all employee activity in Metrc. Filters include:
    - Employee name or ID matching
    - Package/transfer activity
    - Activity date filtering

### Scan Sheets

T3 can generate a Google Sheet populated with all packages from any transfer. Using a bluetooth scanner, scan in the packages in the transfer in any order and get visual feedback on the scanned tag.

- **Green**: tag matched exactly once
- **Yellow**: tag was scanned twice
- **Orange**: tag is not present in the order
- **Red**: tag is missing

[<img alt="T3 Scan Sheet" src="https://img.youtube.com/vi/wUo7-ok5ZLA/0.jpg" width="600px">](https://www.youtube.com/watch?v=wUo7-ok5ZLA)

[*Demo of T3 Scan Sheet*](https://www.youtube.com/watch?v=wUo7-ok5ZLA)

### Metrc History Explorer

Metrc users frequently need to follow the history of a package or plant backwards, often through multiple licenses. This is a *highly* tedious process in vanilla Metrc.

The T3 explorer allows you to traverse an object's history quickly and easily, without needing to perform license changes or repetitive searches.

<img alt="T3 history explorer" src="./images/t3-chrome-extension/metrc-explorer.png" width="600px">

*Metrc history explorer tool*


### Package Graph

This tool maps all of a license's packages onto a graph. Easily follow source packages back in time across an entire license.

<img alt="T3 package graph" src="./images/t3-chrome-extension/package-graph.png" width="600px">

*Metrc history explorer tool*

### Cultivation Tools

- **Bulk Harvest/Manicure**: This tool is T3's most popular feature, and has been used to harvest billions of dollars of flower. 
- **Bulk Destroy**: Rapidly destroy entire sets of plants or plant batches with a single click.
- **Bulk Move Plants/Plant Batches**

### Package Tools
- **CSV Package Creator**: Enables creation of large quantities of packages with a simple CSV upload. The tool intelligently infers sensible default values for new packages, allowing you to input as little data as possible.
  [<img alt="T3 CSV Package Creator" src="https://img.youtube.com/vi/2jeUYYuqz5Y/0.jpg" width="600px">](https://www.youtube.com/watch?v=2jeUYYuqz5Y)

  [*Demo of T3 CSV Package Creator*](https://www.youtube.com/watch?v=2jeUYYuqz5Y)

- **Split Packages Tool**: From a single source package, rapidly generate large sets of child packages. This tool is heavily used by manufacturing licenses.
- **Bulk Attach Package COAs**: Add large numbers of COAs to packages with a simple CSV format.

  <img alt="T3 bulk add COAs" src="./images/t3-chrome-extension/bulk-add-coas.png" width="600px">

  *Bulk add COAs tool*

## Next Steps

[Start your free 30-day T3+ trial](https://dash.trackandtrace.tools)

<img src="https://api.trackandtrace.tools/log/ga" style="display:none;">


<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Chrome Extension : T3+ Features">
