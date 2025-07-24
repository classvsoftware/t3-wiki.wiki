- [Introduction](#introduction)
  - [Templates](#templates)
  - [Layouts](#layouts)
  - [Layout Elements](#layout-elements)
  - [Data List](#data-list)
  - [Default Data](#default-data)
  - [Built-In Data](#built-in-data)
  - [Images](#images)
  - [Settings](#settings)
- [Injecting Values](#injecting-values)
- [Arranging and Styling Text](#arranging-and-styling-text)

---

## Introduction

T3 label PDFs are generated using several different sources that control how the labels will appear:

  &bull; [Templates](#templates)<br>
  &bull; [Layouts](#layouts)<br>
  &bull; [Data List](#data-list)<br>
  &bull; [Default Data](#default-data)<br>
  &bull; [Built-In Data](#built-in-data)<br>
  &bull; [Images](#images)<br>
  &bull; [Settings](#settings)

---
### Templates

Templates control the label surface itself.

- Dimensions (height, width)
- Margins
- Padding
- Page arrangement (not applicable to thermal labels)
  - Rows
  - Columns
  - Gaps
  - Page margins
  - Row/column spacing


**Note**: All template measurements are defined in **inches**.

Here is an example template for a 3"x1" thermal label, with 1/8" margins:

```json
{
  "labelHeightIn": 1,
  "labelPaddingXIn": 0.125,
  "labelPaddingYIn": 0.125,
  "labelWidthIn": 3,
  "numColumns": 1,
  "numRows": 1,
  "pageMarginLeftIn": 0,
  "pageMarginTopIn": 0,
  "pagesizeXIn": 3,
  "pagesizeYIn": 1,
  "xGapIn": 0,
  "yGapIn": 0
}
```
*Note: printable area border drawn as a visual aid*


<img alt="3x1 thermal label template" src="./files/images/labels/templates/3x1.png" width="600px">

*3x1 thermal label template*


Here is an example template for an 8.5"x11" sheet of Avery 8160 labels (3 columns and 10 rows, 30 total), with 1/16" margins:

```json
{
  "labelHeightIn": 1,
  "labelPaddingXIn": 0.0625,
  "labelPaddingYIn": 0.0625,
  "labelWidthIn": 2.625,
  "numColumns": 3,
  "numRows": 10,
  "pageMarginLeftIn": 0.1875,
  "pageMarginTopIn": 0.5,
  "pagesizeXIn": 8.5,
  "pagesizeYIn": 11,
  "xGapIn": 0.125,
  "yGapIn": 0
}
```
*Note: printable area borders drawn as a visual aid*

<img alt="Avery 8160 label template" src="./files/images/labels/templates/avery-8160.png" width="600px">

*Avery 8160 label template*

---
### Layouts

Layouts control what will be printed on each label and how it is arranged. When you are configuring a label, this is where most of the effort will be dedicated.

Things to know:
- Layouts can be **static**, meaning each label will be exactly the same, **dynamic**, which means data is inserted into the label from the [data list](#data-list). Most commonly, layouts are a mix of both.
- Layouts are responsive, meaning they will resize to fit the [template](#templates) dimensions. Usually, they'll be designed to fit specific labels.
- Layouts are made up of one or more [layout elements](#layout-elements).

**Note**: All layout measurements are defined in **width decimal percentages** (For example, 0.05 = 5% of the total dimension).

Here is an example of a layout with a barcode in the top 75%, and text in the bottom 20%. Both the barcode and the text show a package label:

```json
{
  "labelContentLayoutElements": [
    {
      "elementType": "CODE128_BARCODE",
      "valueTemplate": "{{package.label}}",
      "yStartFraction": 0.25
    },
    {
      "elementType": "TEXT",
      "valueTemplate": "{{package.label}}",
      "yEndFraction": 0.2
    }
  ]
}
```

Here is this layout renders in a 3x1 label:

<img alt="Barcode/text layout rendered on 3x1 thermal label" src="./files/images/labels/layouts/thermal-3x1-barcode-label.png" width="600px">

*Barcode/text layout rendered on 3x1 thermal label*

Here is this layout renders in an Avery 8160 label sheet:

<img alt="Barcode/text layout rendered on Avery 8160" src="./files/images/labels/layouts/avery-8160-barcode-label.png" width="600px">

*Barcode/text layout rendered on Avery 8160*

[Learn more about layouts and layout elements](./T3-Labels-:-Building-Label-Layouts)

### Layout Elements

A **layout element** is a single item that appears somewhere on a label.

Things to know:
- Types of avalable layout elements:
  - Paragraphs
  - Tables
  - Images
  - Barcodes
  - QR Codes
  - Boxes
- Layout elements are positioned as rectangles inside the template. The boundaries of the rectangle are specified as percentages of the height and width.
- Textual elements (`TEXT`, `TABLE`) have options to control how the text appears: size, font, spacing, positioning, etc.

**Note**: The default start and end percentages fill the entire printable area (0% and 100%, respectively). Note in the previous example, only one fraction is defined for each layout element.

[Learn more about layouts and layout elements](./T3-Labels-:-Building-Label-Layouts)

---
### Data List

The data list controls how many unique labels are generated, and what data is inserted into each label.

Each item in the data list represents one label. If you wanted to print a set of 5 labels that didn't need any special data into each, you would just create an empty list of length 5:

```json
[
  {},
  {},
  {},
  {},
  {}
]
```

If you wanted to insert two values, say `firstName` and `lastName` into each label, you could specify that as follows:

```json
[
  {
    "firstName": "Mike",
    "lastName": "Smith"
  },
  {
    "firstName": "Jane",
    "lastName": "Jones"
  }
]
```

Package data returned from the T3 APi is structured as follows:

```json
[
  {
    "package": {
      "hostname": "ca.metrc.com",
      "label": "1A4400001234000000005678",
      "item": {
        "name": "Bubba Kush",
        ...
      },
      "isInTransit": false,
      "isOnHold": false,
      "isOnRecall": false,
      ...
    }
  },
  {
    "package": {
      "hostname": "ca.metrc.com",
      "label": "1A4400001234000000005679",
      "item": {
        "name": "1g Wedding Cake Preroll - 5pk",
        ...
      },
      "isInTransit": false,
      "isOnHold": false,
      "isOnRecall": false,
      ...
    }
  }
]
```

How to use add these values to a label is covered in [Injecting Values](#injecting-values)

---
### Default Data

Default data is used in two situations:
- You want to inject a value into all labels, but dont want it included in the layout. (Example: facility address, shared between layouts)
- Items in your data list are missing values, and you want to fall back to a specific value

Default data is usually not needed.

---
### Built-In Data

Built-in data is provided by T3 out of the box. It included text and images that are commonly used by all cannabis businesses.

Examples:
- Warning disclosures
- Warning images specific to states
- Generic cannabis images
- Poison Control Center contact information

---
### Images

Images can be inserted into labels and rendered using an `IMAGE` layout element.

The following is an example of how image data might be passed:

```json
{
  "logo.png": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAO..."
}
```

This image can now be used as follows in a layout element:

```json
{
  "elementType": "IMAGE",
  "valueTemplate": "{{ images['logo.png'] }}"
}
```

---
### Settings

Label settings configure how your labels will appear. Settings used most often:

- How many copies of each label should be printed
- Reversing the print order
- Rotating your layout sideways by 90 degrees
- Enabling/disabling watermark, for trial/error that doesn't count against your monthly quota
- Enabling/disabling debug, for drawing boundaries around each layout element

---

## Injecting Values


TODO Jinja

---

## Arranging and Styling Text

TODO size, style, positioning, tables

Text





<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Labels : Generating Label PDFs">
