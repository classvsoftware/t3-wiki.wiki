- [T3 Chrome Extension T3+ Features](#t3-chrome-extension-t3-features)
  - [Unrestricted Tools](#unrestricted-tools)
  - [Report Generation](#report-generation)
  - [Scan Sheets](#scan-sheets)
  - [History Tools](#history-tools)
    - [T3 Explorer](#t3-explorer)
    - [T3 Graph](#t3-graph)
  - [Cultivation Tools](#cultivation-tools)
    - [Bulk Harvest](#bulk-harvest)
    - [Bulk Manicure](#bulk-manicure)
    - [Bulk Destroy](#bulk-destroy)
    - [Bulk Move](#bulk-move)
  - [Package Tools](#package-tools)
    - [CSV Package Creator](#csv-package-creator)
    - [Split Packages](#split-packages)
    - [CSV Bulk Add COAs](#csv-bulk-add-coas)

## T3 Chrome Extension T3+ Features 

### Unrestricted Tools

The following primary tools have their limits removed with T3+:
- CSV Form Fill
- Label Printing
- Transfer Tools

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



### History Tools

Metrc users frequently need to use Metrc history for a variety of reasons

#### T3 Explorer
#### T3 Graph

### Cultivation Tools
#### Bulk Harvest
#### Bulk Manicure
#### Bulk Destroy
#### Bulk Move

### Package Tools
#### CSV Package Creator
#### Split Packages
#### CSV Bulk Add COAs

