> [!IMPORTANT]
> This wiki is migrating to **[wiki.trackandtrace.tools](https://wiki.trackandtrace.tools)**.
> Please visit the new site for the latest documentation.

- [T3 Chrome Extension - Exports](#t3-chrome-extension---exports)
  - [Quickview Exports](#quickview-exports)
  - [Catalog Exports](#catalog-exports)
  - [Advanced Exports](#advanced-exports)
- [Next Steps](#next-steps)

---

## T3 Chrome Extension - Exports

T3+ includes access to the T3 Chrome Extension report generation tool. This tool allows you to instantly generate advanced reports or complete dumps of your Metrc data and export them in a convenient format like CSV, Excel, or Google Sheets.

Exports give you a very high level of customization:
- Select which columns to export
- Smart filters such as planted/packaged date, wholesale transfers, active/inactive objects, transfer ETA, etc
- Export multiple licenses together
- Export multiple reports at once, merged into a single sheet when possible

Once your export is generated, the following outputs are available:
- CSV direct download
- XSLX
  - Direct download
  - Emailed directly to you
- Export to Google Sheets (requires Google Sign-In)

<img alt="T3 export tool" src="./files/images/t3-chrome-extension/reports.png" width="600px">

*T3 report tool*

### Quickview Exports

Quickview reports give high-level counts of items across a license. Select multiple dimensions to analyze (packages/locations, plants/strains, etc)

<img alt="T3 quickview export" src="./files/images/t3-chrome-extension/quickview-report.png" width="600px">

*T3 quickview export of items/packages*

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

### Catalog Exports

Catalog exports allow you to fully dump entire sets of data, including only the fields you actually need. All catalog exports allow you to load data from *multiple licenses*, all into the same export.

<img alt="T3 catalog export" src="./files/images/t3-chrome-extension/catalog-report.png" width="600px">

*T3 catalog export of harvests*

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

### Advanced Exports

Advanced exports extract and organize important compliance information and business activity.

<img alt="T3 incoming manifest export" src="./files/images/t3-chrome-extension/manifest-report.png" width="600px">

*T3 incoming manifest export*

- **Point-in-time Inventory** displays all active packages on a certain date, to account for Metrc's broken PIT export.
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
- **Scan Sheets** are scannable, color-coded spreadsheets to rapidly check transfer manifest packages. [Learn more](./T3-Chrome-Extension-:-Scan-Sheets)
- **Lab Results** gather all lab results for tested packages in Metrc. Filters include:
  - Package type
  - Package dates
  - Test types
- **Invoices** creates a printable Excel invoice from transfer information already present in Metrc. Address, phone number, manifest packages, and wholesale price are all formatted cleanly in a ready-to-print format.

---

## Next Steps

- Learn about other [T3+ features](./T3-Chrome-Extension-:-T3+-Features)
- Install the [T3 Chrome Extension](https://trackandtrace.tools/extension)
- [Start your free 30-day T3+ trial](https://dash.trackandtrace.tools)

<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Chrome Extension : Exports">
