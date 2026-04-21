> [!IMPORTANT]
> This wiki is migrating to **[wiki.trackandtrace.tools](https://wiki.trackandtrace.tools)**.
> Please visit the new site for the latest documentation.

- [T3 Chrome Extension Primary Features](#t3-chrome-extension-primary-features)
  - [Metrc Search Engine](#metrc-search-engine)
  - [License Dashboard](#license-dashboard)
  - [CSV Form Fill](#csv-form-fill)
  - [Label Printing](#label-printing)
  - [PDF Viewing and Printing](#pdf-viewing-and-printing)
  - [Quick Select](#quick-select)
  - [Auto-generate CSV](#auto-generate-csv)
  - [Batch Submit](#batch-submit)
  - [Cultivation Tools](#cultivation-tools)
  - [Package Tools](#package-tools)
  - [Miscellaneous Tools](#miscellaneous-tools)
  - [Transfer Tools](#transfer-tools)
  - [User Interface Enhancements](#user-interface-enhancements)
  - [Metrc Snowflakes](#metrc-snowflakes)
  - [Quick Scripts](#quick-scripts)
- [Next Steps](#next-steps)

---

## T3 Chrome Extension Primary Features

### Metrc Search Engine

T3 features an advanced in-page search engine that allows you to quickly locate anything in a license with simple text search.

<img alt="T3 Search Bar" src="./files/images/t3-chrome-extension/t3-search-bar.png" width="600px">

*The in-page T3 search bar*

The search engine can locate anything in Metrc, and you can specify filters to drill down to find exactly what you need.

<img alt="Expanded T3 Search Bar" src="./files/images/t3-chrome-extension/t3-search-bar-expanded.png" width="600px">

*The expanded T3 search engine*

Results show important at-a-glance details useful for quick lookups

<img alt="T3 search results" src="./files/images/t3-chrome-extension/t3-search-results.png" width="600px">

*T3 search results*

When using T3, everything in Metrc has its own link. Apply filters to any Metrc table, then use the current URL to re-apply all existing filters.

<img alt="T3 unique link" src="./files/images/t3-chrome-extension/t3-search-link.png" width="600px">

*Unique link automatically assigns Metrc table filters*

### License Dashboard

The T3 interface shows a dashboard summary of all license activity in the last 24 hours.

<img alt="T3 dashboard" src="./files/images/t3-chrome-extension/t3-dashboard.png" width="600px">

*T3 dashboard displaying 24-hour activity in the current license*

### CSV Form Fill

T3 allows you to automatically fill out *any* Metrc form using just a CSV. It is one of the most powerful T3 tools available.

[Full documentation for CSV Form Fill](./T3-Chrome-Extension-:-CSV-Form-Fill)

### Label Printing

T3 can easily generate printable label PDFs prefilled with data taken from Metrc. It supports common label sizes for thermal printers and laser/inkjet printers.

### PDF Viewing and Printing

T3 allows you to quickly and easily view and print PDFs from Metrc, including manifest PDFs and lab result COA PDFs.

<img alt="T3 package context menu" src="./files/images/t3-chrome-extension/t3-package-context-menu.png" width="600px">

*T3 package context menu*

<img alt="T3 COA preview" src="./files/images/t3-chrome-extension/t3-coa-preview.png" width="600px">

*T3 COA preview*

### Quick Select

All T3 Cultivation and Package tools use a quick select interface, allowing you to instantly select any number of Metrc tags for the task at hand.

<img alt="Quick select interface" src="./files/images/t3-chrome-extension/quick-select-overview.png" width="600px">

*Quick select interface*

Rapidly filter plants and packages by common values like strain, location, and item.

<img alt="Quick select autocomplete filter" src="./files/images/t3-chrome-extension/quick-select-autocomplete.png" width="600px">

*Quick select autocomplete filter*

Bulk paste lists of tags to instantly select hundreds at a time.

<img alt="Quick select paste tags" src="./files/images/t3-chrome-extension/quick-select-paste-tags.png" width="600px">

*Quick select paste tags*

### Auto-generate CSV

If you don't want to submit through T3, T3 tools allow you to download a CSV that you can upload to Metrc instead.

### Batch Submit

All T3 Cultivation and Package tools submit to Metrc in batches, ensuring the data is submitted correctly. T3 will automatically re-attempt submits when Metrc intermittently fails.

### Cultivation Tools

T3 offers a suite of tools for rapidly performing large-scale cultivation compliance tasks. Tools intelligently allocate tags and correctly size plant batches.

- **Bulk Mother Clones/Seeds**: Select a mother plant or plant batch, and T3 can generate large numbers of clones and seeds in the correct quantities per plant batch.
- **Bulk Promote Plant Batches**: Select a group of plant batches, earmark a list of tags, and T3 will automatically generate plants using the correct number from each source plant batch.
- **Bulk Create Plant Batch Packages**
- **Bulk Retag Plants**

<img alt="Create plant batches from mothers tool" src="./files/images/t3-chrome-extension/mother-clones.png" width="600px">

*Create plant batches from mothers tool*

### Package Tools

T3 offers a suite of tools for rapidly performing large-scale package compliance tasks. Tools intelligently allocate tags and correctly manage strains and items.

- **Bulk Merge Packages**: Select an item, and T3 can automatically merge all similar packages into one single new package with just a few clicks.
- **Bulk Move Packages**
- **Bulk Finish Packages**

<img alt="Merge packages tool" src="./files/images/t3-chrome-extension/merge-packages.png" width="600px">

*Merge packages tool*

### Miscellaneous Tools

- **Bulk Finish Sales**: Select a date, and T3 will automatically finish all sales prior to that date in the background.
- **Bulk Void Tags**: Select any number of tags and T3 can void them in a single click

<img alt="Void tags tool" src="./files/images/t3-chrome-extension/void-tags.png" width="600px">

*Void tags tool*

### Transfer Tools

The Metrc Transfer Create/Edit form has additional tools:
- Autofill directions
- Autofill same-site transfer
- Autofill package weights
- Toggle Metrc form buttons for quicker tabbing
- Autofill recent destinations (T3+)
- Autofill recent transporters (T3+)
- Autofill package weight/unit/price

<img alt="T3 transfer toolbar" src="./files/images/t3-chrome-extension/t3-transfer-tools.png" width="600px">

*The T3 transfer toolbar*

### User Interface Enhancements

- License picker featuring type-to-autocomplete
- Prevents auto-logout
- Auto-open tabs on load
- Auto-dismiss Metrc warning banners
- Auto-refresh Metrc forms after dialog window is closed
- Dark mode
- Customize Metrc appearance

### Metrc Snowflakes

Metrc no longer adds the CPU-sucking snowflakes during the winter holidays anymore, but T3+ lets you add them again! Customize snowflakes to use emojis, text, or images.

<img alt="T3 snowflakes" src="./files/images/t3-chrome-extension/snowflakes.png" width="600px">

*Custom T3 snowflakes*

### Quick Scripts

T3 "quick scripts" are one-click tools that can save you a lot of clicking or tabbing:
- Automatically expand a tag range in the Change Growth Phase window to account for the Metrc tag range bug
- Automatically fill the Gross Weight and unit of measure fields for the current transfer
- Automatically total all the source package quantities in the New Packages window and enters it into the new package Quantity input
- Automatically check all the plant checkboxes in the Restore Harvested Plants window
- Bulk add package content fields in the New Package window
- Toggle visibilty of Metrc table columns

---

## Next Steps

- Learn more about [T3+ Chrome Extension features](./T3-Chrome-Extension-:-T3+-Features)
- Install the [T3 Chrome Extension](https://trackandtrace.tools/extension)
- [Start your free 30-day T3+ trial](https://dash.trackandtrace.tools)



<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Chrome Extension : Primary Features">
