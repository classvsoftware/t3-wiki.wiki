- [Introduction](#introduction)
- [Generating Label PDFs](#generating-label-pdfs)
- [Installing Printer Drivers](#installing-printer-drivers)
- [Configuring Printer Settings](#configuring-printer-settings)
  - [Zebra](#zebra)
  - [Dymo](#dymo)
  - [Rollo](#rollo)
- [Troubleshooting](#troubleshooting)
  - [DYMO](#dymo-1)
    - [Printer Drivers](#printer-drivers)
    - [Selecting](#selecting)
    - [DPI](#dpi)
    - [Barcode Formatting](#barcode-formatting)
    - [Accessing Print Settings](#accessing-print-settings)
  - [DPI](#dpi-1)
  - [Margins](#margins)
  - [Barcode Sizing](#barcode-sizing)
- [Additional Tips](#additional-tips)
  - [Printing to Networked or Shared Printers](#printing-to-networked-or-shared-printers)
  - [Recommended Software](#recommended-software)

---

## Introduction

The T3 Label Generator produces high-quality PDF labels that can be printed on **any printer**—including thermal, inkjet, and laser models. Whether you're printing on a DYMO 4XL, a Zebra industrial printer, or a standard home inkjet, T3-generated PDFs are fully compatible and optimized for accurate, consistent label printing.

---

## Generating Label PDFs

Before printing, generate your label PDF from within the [T3 Label Generator](./T3-Labels-:-Getting-Started.md). Each label is formatted to standard dimensions based on your template, with attention to margins, DPI, and barcode clarity. You can generate PDFs for:

- Standard thermal label sizes (e.g. 4"x6", 2.25"x1.25")
- Custom label layouts (e.g. 3x1 inch, landscape)
- Multi-label pages (for inkjet or laser full-sheet labels)
- Printing directly onto Metrc tags

Once a label PDF is generated, it can be sent directly to your printer for printing.

---

## Installing Printer Drivers

To ensure compatibility and proper sizing, **always install the latest drivers** for your specific printer model:

- **Windows**: Download drivers from the manufacturer’s website (e.g., DYMO, Zebra, Brother) and follow the installation wizard.
- **macOS**: Most printers are supported via AirPrint or native drivers, but you may still need official software for advanced features.
- **Linux**: Use CUPS-supported drivers or community packages, depending on your printer model.

---

## Configuring Printer Settings

For accurate label output, configure the following settings in your print dialog or printer preferences:

- **Paper Size**: Match your label template size exactly (e.g. 4"x6", 2.25"x1.25")
- **Scaling**: Set scaling to **100%** or **Actual Size**. 
- **Margins**: Use **no margins** or “borderless” settings if available
- **Print Quality / DPI**: For barcode clarity, use **300 DPI** or higher when available. See [Troubleshooting](#troubleshooting) for additional details.



---

### Zebra

### Dymo

### Rollo




---
## Troubleshooting

### DYMO

#### Printer Drivers

Dymo Printers use DYMO connect

#### Selecting 

#### DPI

Dymo printers have two printing modes: 
- Text (300DPI)
- Barcode+Graphics (300x600 DPI). 

Dymo printers need to print in **barcode+graphics/300x600 DPI** mode to properly print barcodes. 

**NOTE:**: The graphics/300x600DPI mode prints slower, but the barcodes are printed much more cleanly. The text/300 DPI mode prints fast, but the barcodes that come out aren't formatted correctly and will have bars that are too fat to scan.

#### Barcode Formatting

The printed barcode width (as it actually appears on the label) needs to be about 3" wide, anything less than that and the scannability goes way down. 

#### Accessing Print Settings

On mac, these are separate dropdowns, but they need to both be changed together (for some weird reason).





On Mac, when printing from Chrome, this menu can be accessed as follows:
Click the "Print" icon from the PDF preview
Click "Print using system dialog" to open up the OS X Menu
Click open "Printer Options", and then click "Printer Features" (which does not look like a button)
The Dymo options menu will open, set the dropdowns as described above.

### DPI

- **Thermal Printers**: Most require 203 or 300 DPI. Low DPI may render barcodes unreadable.
- **Inkjet/Laser Printers**: Default DPI is usually sufficient, but avoid draft mode.

> ✅ **Recommended**: Print a test label and scan the barcode with a reader to confirm readability.

### Margins

- **Thermal Printers**: Should use no margins or 0" margins. Margins added by the print dialog can offset content or cut it off.
- **Inkjet/Laser**: Use templates with built-in margins or full-bleed layouts.

### Barcode Sizing

- **Barcode Too Small**: Increase scaling in the template rather than zooming during printing.
- **Unreadable Barcodes**: Confirm you're printing at 300 DPI and using high-contrast black-on-white designs.
- **Test Regularly**: Always verify barcodes with a scanner before production runs.

---

## Additional Tips

### Printing to Networked or Shared Printers

Ensure the printer is shared and accessible from the device generating labels. PDF files can be copied to any computer on the network and printed using its installed drivers.

### Recommended Software

- **Adobe Acrobat Reader**: Provides the most consistent print scaling
- **DYMO Connect**: For DYMO printers only
- **Preview (macOS)**: Good default, but may introduce scaling without warning

<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Labels : Printing Label PDFs">
