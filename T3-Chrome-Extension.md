- [Introduction](#introduction)
  - [Browser Support](#browser-support)
- [Getting Started](#getting-started)
- [Primary Features](#primary-features)
  - [Metrc Search Engine](#metrc-search-engine)
  - [License Dashboard](#license-dashboard)
  - [CSV Form Fill](#csv-form-fill)
  - [Label Printing](#label-printing)
  - [PDF Viewing and Printing](#pdf-viewing-and-printing)
  - [Quick Select](#quick-select)
  - [Batch Submit](#batch-submit)
  - [Cultivation Tools](#cultivation-tools)
    - [Bulk Mother Clones/Seeds](#bulk-mother-clonesseeds)
    - [Bulk Promote Plant Batches](#bulk-promote-plant-batches)
    - [Bulk Create Plant Batch Packages](#bulk-create-plant-batch-packages)
    - [Bulk Retag Plants](#bulk-retag-plants)
  - [Package Tools](#package-tools)
    - [Merge Packages](#merge-packages)
    - [Bulk Move Packages](#bulk-move-packages)
    - [Bulk Finish Packages](#bulk-finish-packages)
  - [Transfer Tools](#transfer-tools)
  - [User Interface Enhancements](#user-interface-enhancements)
  - [Metrc Snowflakes](#metrc-snowflakes)
  - [Bulk Finish Sales](#bulk-finish-sales)
  - [Bulk Void Tags](#bulk-void-tags)
  - [Quick Scripts](#quick-scripts)
- [T3+ Features](#t3-features)
  - [Unrestricted Tools](#unrestricted-tools)
  - [Report Generation](#report-generation)
  - [Scan Sheets](#scan-sheets)
  - [History Tools](#history-tools)
    - [T3 Explorer](#t3-explorer)
    - [T3 Graph](#t3-graph)
  - [Cultivation Tools](#cultivation-tools-1)
    - [Bulk Harvest](#bulk-harvest)
    - [Bulk Manicure](#bulk-manicure)
    - [Bulk Destroy](#bulk-destroy)
    - [Bulk Move](#bulk-move)
  - [Package Tools](#package-tools-1)
    - [CSV Package Creator](#csv-package-creator)
    - [Split Packages](#split-packages)
    - [CSV Bulk Add COAs](#csv-bulk-add-coas)

## Introduction

The [T3 Chrome Extension](https://trackandtrace.tools/extension) integrates directly with [metrc.com](https://metrc.com). When you're logged into Metrc, T3 will add tools directly into the page.

### Browser Support

T3 is fully supported on Google Chrome. The following browsers also allow you to install Chrome extensions:

- Edge
- Brave
- Opera

T3 is not supported on Firefox or Safari

## Getting Started

You can install the [T3 Chrome Extension](https://trackandtrace.tools/extension) from the Chrome Web Store. 

Once you've installed the extension, you will see the T3 interface added to Metrc the next time you log in. If you've subscribed to [T3+](https://trackandtrace.tools/plus), you will need to register your Metrc username to access T3+ features. 

## Primary Features

### Metrc Search Engine

T3 features an advanced in-page search engine that allows you to quickly locate anything in a license with simple text search.

![T3 Search Bar](./images/t3-chrome-extension/t3-search-bar.png)
*The in-page T3 search bar*

The search engine can locate anything in Metrc, and you can specify filters to drill down to find exactly what you need.

![Expanded T3 Search Bar](./images/t3-chrome-extension/t3-search-bar-expanded.png)
*The expanded T3 search engine*

Results show important at-a-glance details useful for quick lookups

![T3 search results](./images/t3-chrome-extension/t3-search-results.png)
*T3 search results*

When using T3, everything in Metrc has its own link. Apply filters to any Metrc table, then use the current URL to re-apply all existing filters.

![T3 unique link](./images/t3-chrome-extension/t3-search-link.png)
*Unique link automatically assigns Metrc table filters*

### License Dashboard

The T3 interface shows a dashboard summary of all license activity in the last 24 hours.

![T3 dashboard](./images/t3-chrome-extension/t3-dashboard.png)
*T3 dashboard displaying 24-hour activity in the current license*

### CSV Form Fill

T3 allows you to automatically fill out *any* Metrc form using just a CSV.

[![Metrc CSV Autofill](https://img.youtube.com/vi/PyM30jB-G8I/0.jpg)](https://www.youtube.com/watch?v=PyM30jB-G8I)

*Demo of Metrc CSV Autofill*

T3 CSV autofill reads out values from a `.t3csv` template file and writes these values into any Metrc form. The following fields all can be autofilled:

- Text fields
- Dropdown fields
- Slider fields
- Checkboxes
- Autocomplete fields (Packages, Locations, Strains, Items, etc)
- Photos

[![Formatting Different Inputs for Metrc CSV Autofill](https://img.youtube.com/vi/kCKC4SFMJH4/0.jpg)](https://www.youtube.com/watch?v=kCKC4SFMJH4)

*Demo of different form field types in T3 csv autofill*

T3 free version limits the number of rows. T3+ has unlimited form fills.

### Label Printing

T3 can easily generate printable label PDFs prefilled with data taken from Metrc.

T3 free version limits the number of tags. T3+ has unlimited label printing.

### PDF Viewing and Printing

T3 allows you to quickly and easily view and print PDFs from Metrc, including manifest PDFs and lab result COA PDFs.

![T3 package context menu](./images/t3-chrome-extension/t3-package-context-menu.png)
*T3 package context menu*

![T3 COA preview](./images/t3-chrome-extension/t3-coa-preview.png)
*T3 COA preview*

### Quick Select

All T3 Cultivation and Package tools use a quick select interface, allowing you to instantly select any number of Metrc tags for the task at hand.

### Batch Submit

All T3 Cultivation and Package tools submit to Metrc in batches, ensuring the data is submitted correctly. T3 will automatically re-attempt submits when Metrc intermittently fails.

### Cultivation Tools
#### Bulk Mother Clones/Seeds
#### Bulk Promote Plant Batches
#### Bulk Create Plant Batch Packages
#### Bulk Retag Plants

### Package Tools
#### Merge Packages
#### Bulk Move Packages
#### Bulk Finish Packages

### Transfer Tools

The Metrc Transfer Create/Edit form has additional tools:
- Autofill directions
- Autofill same-site transfer
- Autofill package weights
- Toggle form buttons for quicker tabbing
- Autofill recent destinations (T3+)
- Autofill recent transporters (T3+)
- Autofill package weight/unit/price

### User Interface Enhancements

- License picker featuring type-to-autocomplete
- Prevents auto-logout
- Auto-open tabs on load
- Auto-dismiss Metrc warning banners
- Auto-refresh Metrc forms after dialog window is closed
- Dark mode
- Customize Metrc appearance

### Metrc Snowflakes

Metrc no longer adds the CPU-sucking snowflakes during the winter holidays anymore, but T3+ lets you add them again! Customize snowflakes to 

### Bulk Finish Sales

### Bulk Void Tags

### Quick Scripts

T3 "quick scripts" are one-click tools that can save you a lot of clicking or tabbing:
- Automatically expand a tag range in the Change Growth Phase window to account for the Metrc tag range bug
- Automatically fill the Gross Weight and unit of measure fields for the current transfer
- Automatically total all the source package quantities in the New Packages window and enters it into the new package Quantity input
- Automatically check all the plant checkboxes in the Restore Harvested Plants window
- Bulk add package content fields in the New Package window
- Toggle visibilty of Metrc table columns

## T3+ Features

### Unrestricted Tools

The following primary tools have their limits removed with T3+:
- CSV Form Fill
- Label Printing
- Transfer Tools

### Report Generation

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

