
- [T3 Chrome Extension Primary Features](#t3-chrome-extension-primary-features)
  - [Metrc Search Engine](#metrc-search-engine)
  - [License Dashboard](#license-dashboard)
  - [CSV Form Fill](#csv-form-fill)
    - [T3 uses lots of CSV files, where can I get CSV editing software?](#t3-uses-lots-of-csv-files-where-can-i-get-csv-editing-software)
    - [Overview](#overview)
    - [Understanding the T3 CSV Form Fill tool](#understanding-the-t3-csv-form-fill-tool)
    - [Supported field types](#supported-field-types)
    - [Tips for using T3 CSV Form Fill](#tips-for-using-t3-csv-form-fill)
    - [Understanding the .t3csv file format](#understanding-the-t3csv-file-format)
    - [Inserting Files and Photos](#inserting-files-and-photos)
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

## T3 Chrome Extension Primary Features

### Metrc Search Engine

T3 features an advanced in-page search engine that allows you to quickly locate anything in a license with simple text search.

<img alt="T3 Search Bar" src="./images/t3-chrome-extension/t3-search-bar.png" width="600px">

*The in-page T3 search bar*

The search engine can locate anything in Metrc, and you can specify filters to drill down to find exactly what you need.

<img alt="Expanded T3 Search Bar" src="./images/t3-chrome-extension/t3-search-bar-expanded.png" width="600px">

*The expanded T3 search engine*

Results show important at-a-glance details useful for quick lookups

<img alt="T3 search results" src="./images/t3-chrome-extension/t3-search-results.png" width="600px">

*T3 search results*

When using T3, everything in Metrc has its own link. Apply filters to any Metrc table, then use the current URL to re-apply all existing filters.

<img alt="T3 unique link" src="./images/t3-chrome-extension/t3-search-link.png" width="600px">

*Unique link automatically assigns Metrc table filters*

### License Dashboard

The T3 interface shows a dashboard summary of all license activity in the last 24 hours.

<img alt="T3 dashboard" src="./images/t3-chrome-extension/t3-dashboard.png" width="600px">

*T3 dashboard displaying 24-hour activity in the current license*

### CSV Form Fill

T3 allows you to automatically fill out *any* Metrc form using just a CSV. It is one of the most powerful T3 tools available.

[<img alt="Metrc CSV Autofill" src="https://img.youtube.com/vi/PyM30jB-G8I/0.jpg" width="600px">](https://www.youtube.com/watch?v=PyM30jB-G8I)

[*Demo of Metrc CSV Autofill*](https://www.youtube.com/watch?v=PyM30jB-G8I)

#### T3 uses lots of CSV files, where can I get CSV editing software?

[Modern CSV](https://www.moderncsv.com/) is the recommended software for editing CSVs. The basic version is free to use.

#### Overview

T3 CSV autofill reads out values from a `.t3csv` template file and writes these values into any Metrc form. The following fields all can be autofilled:

- Text fields
- Dropdown fields
- Slider fields
- Checkboxes
- Autocomplete fields (Packages, Locations, Strains, Items, etc)
- Photos

[<img alt="Formatting Different Inputs for Metrc CSV Autofill" src="https://img.youtube.com/vi/kCKC4SFMJH4/0.jpg" width="600px">](https://www.youtube.com/watch?v=kCKC4SFMJH4)

[*Demo of different form field types in T3 csv autofill*](https://www.youtube.com/watch?v=kCKC4SFMJH4)

T3 free version limits the number of rows. T3+ has unlimited form fills.

#### Understanding the T3 CSV Form Fill tool

<img alt="T3 CSV Form Fill menu" src="./images/t3-chrome-extension/t3-csv-form-fill-menu.png" width="600px">

*The T3 CSV Form Fill menu at the top of every Metrc form*

The menu has the following options

- **DOWNLOAD EMPTY TEMPLATE**: T3 will analyze the Metrc form and download an empty `.t3csv` template that you can fill out with any spreadsheet software like Excel or Google Sheets.
- **EXPORT FORM DATA**: T3 will read any values you have filled out in the form and download a prefilled `.t3csv` file. This is useful for figuring out how to fill out a `.t3csv` template to accomplish autofilling values in a particular way.
- **PRELOAD IMAGES**: This is used only when you need to upload images. [Read on to learn how to autofill images and other files.](#inserting-files-and-photos)
- **AUTOFILL T3 CSV**: Prompts you to select a filled `.t3csv` file, which is autofilled into the form. This should only be done once each time a Metrc modal form is opened.

#### Supported field types

The following table describes what values T3 is capable of autofilling:

| Field type   | Example Metrc field | How to enter in a `.t3csv` template  |
| -------------|---------------------|--------------------------------------|
| Text         | Package note        | Enter the text as you normally would, e.g. `Example` |
| Number       | Package quantity    | Enter the number as you normally would, e.g. `15` |
| Dropdown     | Item Category       | Enter the text exactly as it appears in the dropdown, e.g. `Flower` |
| Slider       | Strain Indica %     | Enter the percentage as a number, e.g. `50`
| Checkbox     | Use same pkg item   | Leave blank for unchecked, otherwise any entered value is checked |
| Autocomplete | Package item        | Enter the text that appears in the autocomoplete input, e.g. for a package autocomplete, the full package tag `1A4400000001000000001234` |
| Photo        | Packaging Photo     | Enter the exact filename of the preloaded photo, e.g. `blue_dream_01.png` |

Watch a demo [here](https://www.youtube.com/watch?v=kCKC4SFMJH4)

#### Tips for using T3 CSV Form Fill

- **CSV Form Fill uses a special `.t3csv` file format**.
  - You will fill out data into a `.t3csv` and upload it to automatically fill out any Metrc form. [Watch the Demo to see how it works.](https://www.youtube.com/watch?v=PyM30jB-G8I)
- **Every Metrc form can be filled with CSV Form Fill**. You are able to completely fill out a Create Transfer form with multiple transporters, packages, layovers, and destinations with a `.t3csv`.
- **Always start with a blank Metrc form**. CSV Form Fill can only be used on a fresh Metrc form. If you've already started typing in values, or have alredy attempted a CSV form fill, close and re-open the Metrc modal window to reset the form.
- **A `.t3csv` will be mostly empty**. T3 will skip empty cells, so you can use a `.t3csv` template to autofill as much or as little as you want.
- **Each Metrc form has its own `.t3csv` template**. For example, the "Create Packages" Metrc form will uses a different template than "Adjust Packages".
- **If you're not sure how to fill out a `.t3csv`, fill out the Metrc form and export it**. When you export a filled out Metrc form, T3 will generate a pre-filled `.t3csv` template. Using this pre-filled file to autofill a fresh Metrc form will identically re-create what you had previously entered.
- **CSV Form Fill supports filling out nested Metrc inputs**. For example, to create an item with multiple ingredients, stack the ingredient names before starting the next item. T3 will automatically create the additional rows.
  
  An example is shown below:

|||
|-|-|
| line in repeaterData | ingredient in line.itemIngredients |
| itemName             | ingredientName                     |
| Item Name            | Ingredient Name                    |
| ItemA                | ItemA Ingredient1                  |
|                      | ItemA Ingredient2                  |
|                      | ItemA Ingredient3                  |
| ItemB                | ItemB Ingredient1                  |
|                      | ItemB Ingredient2                  |
| ItemC                | ItemC Ingredient1                  |
|                      | ItemC Ingredient2                  |
|                      | ItemC Ingredient3                  |
|                      | ItemC Ingredient4                  |

#### Understanding the .t3csv file format

A `.t3csv` file is essentially the same as a regular `.csv` file. The only difference is that the top two rows are reserved for form data, and the column headers start in row 3.

**NOTE: T3 will generate these files for you**

Here's an example of a regular `.csv` file:

| Plant ID                  | Strain Name      | Growth Phase | Planted Date |
|---------------------------|------------------|--------------|--------------|
| 1A4400000000123400001234  | Blue Dream       | Vegetative   | 2024-06-01   |
| 1A4400000000123400001235  | OG Kush          | Flowering    | 2024-06-02   |
| 1A4400000000123400001236  | Sour Diesel      | Flowering    | 2024-05-30   |
| 1A4400000000123400001237  | Green Crack      | Flowering    | 2024-06-03   |

Here's that same data in a `.t3csv` file:

|||||
|---------------------------|----------------------|----------------------|----------------------|
| line in repeaterData      | line in repeaterData | line in repeaterData | line in repeaterData |
| plantTag                  | strainName           | growthPhaseName      | plantedDate          |
| Plant ID                  | Strain Name          | Growth Phase         | Planted Date         |
| 1A4400000000123400001234  | Blue Dream           | Vegetative           | 2024-06-01           |
| 1A4400000000123400001235  | OG Kush              | Flowering            | 2024-06-02           |
| 1A4400000000123400001236  | Sour Diesel          | Flowering            | 2024-05-30           |
| 1A4400000000123400001237  | Green Crack          | Flowering            | 2024-06-03           |

Note that from row 3 and below, it's exactly the same as the `.csv`. The top two rows should never be modified.

#### Inserting Files and Photos 

T3 can automatically insert and upload photos, but it requires an additional step. The process is as follows:

1) **Prepare your photo files**. Any photos you wish to upload should be placed inside a single folder.
2) **Fill out your `.t3csv`.**. In a photo field (for example, ProductPhoto), enter the filename of the photo you wish to autofll. For example, `blue_dream_01.png` 
3) **Preload your photos**. In the T3 Form Fill menu, select **PRELOAD IMAGES**, and select the **folder** that contains all the images.
4) **Click AUTOFILL T3 CSV to Upload your `.t3csv`**. T3 will match the filenames to the prefilled photos, and automatically upload and select them in the Metrc form.

Watch a demo [here](https://www.youtube.com/watch?v=kCKC4SFMJH4)

### Label Printing

T3 can easily generate printable label PDFs prefilled with data taken from Metrc.

T3 free version limits the number of tags. T3+ has unlimited label printing.

### PDF Viewing and Printing

T3 allows you to quickly and easily view and print PDFs from Metrc, including manifest PDFs and lab result COA PDFs.

<img alt="T3 package context menu" src="./images/t3-chrome-extension/t3-package-context-menu.png" width="600px">

*T3 package context menu*

<img alt="T3 COA preview" src="./images/t3-chrome-extension/t3-coa-preview.png" width="600px">

*T3 COA preview*

### Quick Select

All T3 Cultivation and Package tools use a quick select interface, allowing you to instantly select any number of Metrc tags for the task at hand.

<img alt="Quick select interface" src="./images/t3-chrome-extension/quick-select-overview.png" width="600px">

*Quick select interface*

Rapidly filter plants and packages by common values like strain, location, and item.

<img alt="Quick select autocomplete filter" src="./images/t3-chrome-extension/quick-select-autocomplete.png" width="600px">

*Quick select autocomplete filter*

Bulk paste lists of tags to instantly select hundreds at a time.

<img alt="Quick select paste tags" src="./images/t3-chrome-extension/quick-select-paste-tags.png" width="600px">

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

<img alt="Create plant batches from mothers tool" src="./images/t3-chrome-extension/mother-clones.png" width="600px">

*Create plant batches from mothers tool*

### Package Tools

T3 offers a suite of tools for rapidly performing large-scale package compliance tasks. Tools intelligently allocate tags and correctly manage strains and items.

- **Bulk Merge Packages**: Select an item, and T3 can automatically merge all similar packages into one single new package with just a few clicks.
- **Bulk Move Packages**
- **Bulk Finish Packages**

<img alt="Merge packages tool" src="./images/t3-chrome-extension/merge-packages.png" width="600px">

*Merge packages tool*

### Miscellaneous Tools

- **Bulk Finish Sales**: Select a date, and T3 will automatically finish all sales prior to that date in the background.
- **Bulk Void Tags**: Select any number of tags and T3 can void them in a single click

<img alt="Void tags tool" src="./images/t3-chrome-extension/void-tags.png" width="600px">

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

<img alt="T3 transfer toolbar" src="./images/t3-chrome-extension/t3-transfer-tools.png" width="600px">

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

<img alt="T3 snowflakes" src="./images/t3-chrome-extension/snowflakes.png" width="600px">

*Custom T3 snowflakes*

### Quick Scripts

T3 "quick scripts" are one-click tools that can save you a lot of clicking or tabbing:
- Automatically expand a tag range in the Change Growth Phase window to account for the Metrc tag range bug
- Automatically fill the Gross Weight and unit of measure fields for the current transfer
- Automatically total all the source package quantities in the New Packages window and enters it into the new package Quantity input
- Automatically check all the plant checkboxes in the Restore Harvested Plants window
- Bulk add package content fields in the New Package window
- Toggle visibilty of Metrc table columns

## Next Steps

- Install the [T3 Chrome Extension](https://trackandtrace.tools/extension)
- Learn more about [T3+ features](./T3-Chrome-Extension-:-T3+-Features) for the T3 Chrome Extension
  

<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Chrome Extension : Primary Features">
