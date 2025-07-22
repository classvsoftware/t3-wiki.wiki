- [Introduction](#introduction)
- [Generating Label PDFs](#generating-label-pdfs)
- [Installing Printer Drivers](#installing-printer-drivers)
- [Configuring Printer Settings](#configuring-printer-settings)
  - [Zebra](#zebra)
  - [Dymo](#dymo)
  - [Rollo](#rollo)
- [Troubleshooting](#troubleshooting)
  - [DYMO](#dymo-1)
  - [DPI](#dpi)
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

> 🔧 **Tip**: After installing drivers, restart your machine to ensure the printer is fully recognized.

---

## Configuring Printer Settings

For accurate label output, configure the following settings in your print dialog or printer preferences:

- **Paper Size**: Match your label template size (e.g. 4"x6", 2.25"x1.25")
- **Orientation**: Most thermal labels should be printed in **landscape**
- **Scaling**: Set scaling to **100%** or **Actual Size**. Avoid “Fit to Page.”
- **Margins**: Use **no margins** or “borderless” settings if available
- **Print Quality / DPI**: For barcode clarity, use **300 DPI** or higher



---

### Zebra

### Dymo

### Rollo




---
## Troubleshooting

### DYMO

- **Driver Required**: Ensure the DYMO Connect software is installed; DYMO Label v.8 may not be compatible.
- **Browser Limitation**: Some web browsers struggle with direct DYMO printing—download the PDF and print from Acrobat or DYMO software.
- **Scaling Issues**: Always double-check that "Fit to Page" is disabled.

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
