- [](#)
  - [Next Steps](#next-steps)

---

## Introduction

Layouts control what will be printed on each label and how it is arranged. \

Things to know:
- Layouts can be **static**, meaning each label will be exactly the same, **dynamic**, which means data is inserted into the label from the data list. Most commonly, layouts are a mix of both.
- Layouts are responsive, meaning they will resize to fit the [template](./T3-Labels-:-Label-Templates) dimensions. Usually, they'll be designed to fit specific labels.
- Layouts are made up of one or more [layout elements](#layout-elements).

The entire label layout specification can be viewed [here](https://api.trackandtrace.tools/v2/docs/#:~:text=T3LabelContentLayoutConfig)

### Examples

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

### Layout Elements

A **layout element** is a single item that appears somewhere on a label.

Available options:
- `TEXT`
- `TABLE`
- `IMAGE`
- `CODE128_BARCODE`
- `QR_CODE`
- `BOX`

### Position and Sizing

Layout elements are positioned as rectangles inside the template. The boundaries of the rectangle are specified as percentages of the height and width. This is done to allow for the label

All layout element measurements are defined in **width decimal percentages** (For example, 0.05 = 5% of the total dimension).

Layout elements use the following four values to define size and position:
- `xStartFraction`
- `xEndFraction`
- `yStartFraction`
- `yEndFraction`

**Note**: The default start and end percentages fill the entire printable area (0% and 100%, respectively). Note in the previous example, only one fraction is defined for each layout element.

Examples: TOOD

#### Aspect Ratio Limits

By default, layouts will fill the available template width and height. You can define ma minimum and maximum aspect ratio for the layout, which will limit how much it will "stretch".

Example: TODO

### Textual Elements

Textual elements (`TEXT`, `TABLE`) have options to control how the text appears: size, font, spacing, positioning, etc.

Textual elements also allow you specify how the text will behave inside the boundaries of the layout element:
- `ALLOW_OVERFLOW`
- `TRUNCATE_TEXT`
- `SHRINK_TEXT`

---

## Next Steps

- [Start your free 30-day T3+ trial](https://dash.trackandtrace.tools)


<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Labels : Label Layouts">
