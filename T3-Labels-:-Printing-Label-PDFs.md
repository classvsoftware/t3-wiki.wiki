- [Introduction](#introduction)
- [Generating Label PDFs](#generating-label-pdfs)
- [Selecting a Label Printer](#selecting-a-label-printer)
  - [Types of Printers](#types-of-printers)
  - [Cost](#cost)
- [Installing Printer Drivers](#installing-printer-drivers)
  - [Inkjet/Laser Printers](#inkjetlaser-printers)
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

The T3 Label Generator produces PDF labels that can be printed on **any printer**—including thermal, inkjet, and laser models. Some printers will print PDFs correctly out of the box, and some will require some configuration.

---

## Generating Label PDFs

Generate your label PDF from within the [T3 Label Studio](./T3-Chrome-Extension-:-Label-Studio) or with the [T3 API Label Endpoints](https://api.trackandtrace.tools/v2/docs/#/Labels). Each label in the PDF is formatted to the exact dimensions based on your template configuration.

Once a label PDF is generated, it can be sent directly to your printer for printing.

---

## Selecting a Label Printer

Choosing a label printer involves balancing a number of factors:

Choosing a label printer involves balancing several key factors:

- **Label Size**: Smaller labels require more precise printing, especially if they contain small text or barcodes. This typically means a higher DPI printer. Larger labels may require a printer with a bigger form factor to accommodate the media.

- **Print Volume**: Consider how many labels you need to print on a daily or weekly basis. High-volume operations benefit from industrial-grade printers designed for continuous use, while low-volume needs can often be met with desktop models.

- **Print Type**: Options include thermal transfer, direct thermal, inkjet, and laser. Thermal printers are the most common in industrial environments due to their speed and durability. Inkjet and laser printers are better suited for full-color printing or label sheets.

- **Print Speed**: In high-throughput settings, print speed can become a bottleneck. Look for specifications in inches per second (IPS) to evaluate performance.

- **Connectivity**: Ensure compatibility with your systems. USB is standard, but Ethernet is ideal for shared workstations or networked environments. Some models also offer Wi-Fi or Bluetooth.

- **DPI (Dots Per Inch)**: Lower DPI (203 dpi) is suitable for larger labels or basic use cases. Higher DPI (typically 300 dpi or more) is essential for printing legible small fonts, sharp barcodes, and detailed graphics. Most base-tier thermal printers print at 203 dpi, and increasing DPI incurs a substantial jump in printer cost.

- **Label Durability**: For long-lasting labels or those exposed to heat, moisture, or abrasion, thermal transfer printers are preferable. Direct thermal is acceptable for short-term labeling where durability is less critical.

- **Color Printing**: Most thermal printers are monochrome. If your labels require color—for branding, compliance symbols, or product identification—you’ll need a printer that supports color output, such as an inkjet or laser model.

- **Cutter/Peeler Options**: Some printers include built-in cutters or peel-and-present mechanisms that can greatly improve efficiency in high-volume labeling workflows.

### Types of Printers

**Direct Thermal** printers use heat-sensitive paper and do not require ink or ribbons. They are simpler and cheaper to operate but produce labels that fade over time, making them better for short-term use such as shipping labels.

**Thermal Transfer** printers use a ribbon to melt ink onto the label surface, producing long-lasting, high-contrast prints. These are ideal for labels that must withstand moisture, sunlight, or long storage periods. Some thermal transfer printers are capable of printing directly onto *Metrc tags*, eliminating the need for separate labels. Be sure to verify compatibility with Metrc-supplied tag stock before purchasing.

**Inkjet and Laser Printers** are best suited for printing on label sheets from vendors like Avery. These are commonly used for small batch jobs. While they offer flexibility, they are generally slower and less durable than thermal options.

### Cost

Thermal printers typically have a higher upfront cost but lower operating costs over time due to fewer consumables. Inkjet and laser printers may be cheaper to acquire, but the cost of toner or ink and label sheets adds up quickly.

Factor in ribbon, label rolls, and maintenance when estimating total cost of ownership for thermal units.

---

## Installing Printer Drivers

### Inkjet/Laser Printers

If you're printing sheets of labels (8.5x11"), you're likely using an inkjet or laser printer.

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
