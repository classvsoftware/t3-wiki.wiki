
- [T3 Chrome Extension Primary Features](#t3-chrome-extension-primary-features)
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

## T3 Chrome Extension Primary Features

### Metrc Search Engine

T3 features an advanced in-page search engine that allows you to quickly locate anything in a license with simple text search.

<img alt="T3 Search Bar" src="./images/t3-chrome-extension/t3-search-bar.png" style="max-width:400px; width:100%">
*The in-page T3 search bar*

The search engine can locate anything in Metrc, and you can specify filters to drill down to find exactly what you need.

<img alt="Expanded T3 Search Bar" src="./images/t3-chrome-extension/t3-search-bar-expanded.png" style="max-width:400px; width:100%">
*The expanded T3 search engine*

Results show important at-a-glance details useful for quick lookups

<img alt="T3 search results" src="./images/t3-chrome-extension/t3-search-results.png" style="max-width:400px; width:100%">
*T3 search results*

When using T3, everything in Metrc has its own link. Apply filters to any Metrc table, then use the current URL to re-apply all existing filters.

<img alt="T3 unique link" src="./images/t3-chrome-extension/t3-search-link.png" style="max-width:400px; width:100%">
*Unique link automatically assigns Metrc table filters*

### License Dashboard

The T3 interface shows a dashboard summary of all license activity in the last 24 hours.

<img alt="T3 dashboard" src="./images/t3-chrome-extension/t3-dashboard.png" style="max-width:400px; width:100%">

*T3 dashboard displaying 24-hour activity in the current license*

### CSV Form Fill

T3 allows you to automatically fill out *any* Metrc form using just a CSV.

[<img alt="Metrc CSV Autofill" src="https://img.youtube.com/vi/PyM30jB-G8I/0.jpg" style="width:100%; max-width:400px;">](https://www.youtube.com/watch?v=PyM30jB-G8I)

[*Demo of Metrc CSV Autofill*](https://www.youtube.com/watch?v=PyM30jB-G8I)

T3 CSV autofill reads out values from a `.t3csv` template file and writes these values into any Metrc form. The following fields all can be autofilled:

- Text fields
- Dropdown fields
- Slider fields
- Checkboxes
- Autocomplete fields (Packages, Locations, Strains, Items, etc)
- Photos

[<img alt="Formatting Different Inputs for Metrc CSV Autofill" src="https://img.youtube.com/vi/kCKC4SFMJH4/0.jpg" style="width:100% max-width:400px;">](https://www.youtube.com/watch?v=kCKC4SFMJH4)

[*Demo of different form field types in T3 csv autofill*](https://www.youtube.com/watch?v=kCKC4SFMJH4)

T3 free version limits the number of rows. T3+ has unlimited form fills.

### Label Printing

T3 can easily generate printable label PDFs prefilled with data taken from Metrc.

T3 free version limits the number of tags. T3+ has unlimited label printing.

### PDF Viewing and Printing

T3 allows you to quickly and easily view and print PDFs from Metrc, including manifest PDFs and lab result COA PDFs.

<img alt="T3 package context menu" src="./images/t3-chrome-extension/t3-package-context-menu.png" style="max-width:400px; width:100%">

*T3 package context menu*

<img alt="T3 COA preview" src="./images/t3-chrome-extension/t3-coa-preview.png" style="max-width:400px; width:100%">

*T3 COA preview*

### Quick Select

All T3 Cultivation and Package tools use a quick select interface, allowing you to instantly select any number of Metrc tags for the task at hand.

<img alt="Quick select interface" src="./images/t3-chrome-extension/quick-select-overview.png" style="max-width:400px; width:100%">

*Quick select interface*

Rapidly filter plants and packages by common values like strain, location, and item.

<img alt="Quick select autocomplete filter" src="./images/t3-chrome-extension/quick-select-autocomplete.png" style="max-width:400px; width:100%">

*Quick select autocomplete filter*

Bulk paste lists of tags to instantly select hundreds at a time.

<img alt="Quick select paste tags" src="./images/t3-chrome-extension/quick-select-paste-tags.png" style="max-width:400px; width:100%">

*Quick select paste tags*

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
