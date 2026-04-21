> [!IMPORTANT]
> This wiki is migrating to **[wiki.trackandtrace.tools](https://wiki.trackandtrace.tools)**.
> Please visit the new site for the latest documentation.

- [CSV Form Fill](#csv-form-fill)
  - [T3 uses lots of CSV files, where can I get CSV editing software?](#t3-uses-lots-of-csv-files-where-can-i-get-csv-editing-software)
  - [Overview](#overview)
  - [Understanding the T3 CSV Form Fill tool](#understanding-the-t3-csv-form-fill-tool)
  - [Supported field types](#supported-field-types)
  - [Tips for using T3 CSV Form Fill](#tips-for-using-t3-csv-form-fill)
  - [Understanding the .t3csv file format](#understanding-the-t3csv-file-format)
  - [Inserting Files and Photos](#inserting-files-and-photos)
- [Free CSV Form Fill for External Incoming Transfers](#free-csv-form-fill-for-external-incoming-transfers)
- [Next Steps](#next-steps)

---

## CSV Form Fill

T3 allows you to automatically fill out *any* Metrc form using just a CSV. It is one of the most powerful T3 tools available.

[<img alt="Metrc CSV Autofill" src="https://img.youtube.com/vi/PyM30jB-G8I/0.jpg" width="600px">](https://www.youtube.com/watch?v=PyM30jB-G8I)

[*Demo of Metrc CSV Autofill*](https://www.youtube.com/watch?v=PyM30jB-G8I)

### T3 uses lots of CSV files, where can I get CSV editing software?

[Modern CSV](https://www.moderncsv.com/) is the recommended software for editing CSVs. The basic version is free to use.

### Overview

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

### Understanding the T3 CSV Form Fill tool

<img alt="T3 CSV Form Fill menu" src="./files/images/t3-chrome-extension/t3-csv-form-fill-menu.png" width="600px">

*The T3 CSV Form Fill menu at the top of every Metrc form*

The menu has the following options

- **DOWNLOAD EMPTY TEMPLATE**: T3 will analyze the Metrc form and download an empty `.t3csv` template that you can fill out with any spreadsheet software like Excel or Google Sheets.
- **EXPORT FORM DATA**: T3 will read any values you have filled out in the form and download a prefilled `.t3csv` file. This is useful for figuring out how to fill out a `.t3csv` template to accomplish autofilling values in a particular way.
- **PRELOAD IMAGES**: This is used only when you need to upload images. [Read on to learn how to autofill images and other files.](#inserting-files-and-photos)
- **AUTOFILL T3 CSV**: Prompts you to select a filled `.t3csv` file, which is autofilled into the form. This should only be done once each time a Metrc modal form is opened.
- **RESET FORM**: Removes all added rows from the Metrc form, and clears any inputs.
- **FORM FILL STRATEGY**: Forms can be filled one of two ways:
  - ADD INPUTS BEFORE FILLING: Used to fill out a new form
  - OVERWRITE INPUTS: Used to only set specific values ina form

### Supported field types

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

### Tips for using T3 CSV Form Fill

- **CSV Form Fill uses a special `.t3csv` file format**.
  - You will fill out data into a `.t3csv` and upload it to automatically fill out any Metrc form. [Watch the Demo to see how it works.](https://www.youtube.com/watch?v=PyM30jB-G8I)
- **Every Metrc form can be filled with CSV Form Fill**. You are able to completely fill out a Create Transfer form with multiple transporters, packages, layovers, and destinations with a `.t3csv`.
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

### Understanding the .t3csv file format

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

### Inserting Files and Photos

T3 can automatically insert and upload photos, but it requires an additional step. The process is as follows:

1) **Prepare your photo files**. Any photos you wish to upload should be placed inside a single folder.
2) **Fill out your `.t3csv`.**. In a photo field (for example, ProductPhoto), enter the filename of the photo you wish to autofll. For example, `blue_dream_01.png`
3) **Preload your photos**. In the T3 Form Fill menu, select **PRELOAD IMAGES**, and select the **folder** that contains all the images.
4) **Click AUTOFILL T3 CSV to Upload your `.t3csv`**. T3 will match the filenames to the prefilled photos, and automatically upload and select them in the Metrc form.

Watch a demo [here](https://www.youtube.com/watch?v=kCKC4SFMJH4)

---

## Free CSV Form Fill for External Incoming Transfers

When a state transitions to Metrc (either from another provider like Biotrack or when a state newly legalizes), Metrc uses **external transfers** to allow licenses to add existing inventory into Metrc.

As of T3 v1.91.0, **T3 removes the CSV Form Fill limits on New Incoming Transfer form for *all* users** (Transfer Dropdown → External → Incoming Tab → New Transfer). Any T3 user, free or paid, can now onboard their entire inventory into Metrc using the powerful T3 CSV Form Fill tool.

Below shows an example .t3.csv template filled out, and the resulting form once it's imported.


   <img src="./files/images/t3-chrome-extension/filled-csv-template.png" alt="CSV Form Fill template, completed with values for a New Incoming Transfer" width="600px">

   *CSV Form Fill template, completed with values for a New Incoming Transfer*


   <img src="./files/images/t3-chrome-extension/filled-incoming-transfer-form.png" alt="New Incoming Transfer form filled with values after AUTOFILL T3 CSV was used" width="600px">

   *New Incoming Transfer form filled with values after AUTOFILL T3 CSV was used*

---

## Next Steps

- Learn about other [T3+ features](./T3-Chrome-Extension-:-T3+-Features)
- Install the [T3 Chrome Extension](https://trackandtrace.tools/extension)
- [Start your free 30-day T3+ trial](https://dash.trackandtrace.tools)

<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Chrome Extension : CSV Form Fill">
