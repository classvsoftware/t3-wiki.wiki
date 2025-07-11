- [Label PDF Generator](#label-pdf-generator)
  - [Label Generation via the Chrome Extension](#label-generation-via-the-chrome-extension)
  - [Label Generation via the T3 API](#label-generation-via-the-t3-api)
- [Next Steps](#next-steps)

---

## Label PDF Generator

T3 can easily generate printable label PDFs prefilled with data taken from Metrc. It supports common label sizes for thermal printers and laser/inkjet printers.

### Label Generation via the Chrome Extension

The T3 Chrome Extension offers a smooth interface to quickly generate and download label PDFs.

<img src="./images/labels/label-generation-extension-interface.png" alt="T3 Chrome Extension label generation interface" width="600px">

*T3 Chrome Extension label generation interface*

To generate a label PDF, you'll select the following values:
- What label format you are printing on (e.g. 3x1 thermal labels)
- What label layout you want (e.g., a Code 128 barcode with package description and tag number)
- The list of package tags you need labels for (if applicable)

**The T3 API will automatically load all the package information and fill it into the labels**

Packages can be selected in the following ways:
- Paste a list of package tags
- Search for tags with autocomplete
- Autofill highlighted packages in the Metrc interface

### Label Generation via the T3 API

All labels can also be [generated via the T3 API](https://api.trackandtrace.tools/v2/docs/#/Labels)

---

## Next Steps

- Learn about other [T3+ features](./T3-Chrome-Extension-:-T3+-Features)
- Install the [T3 Chrome Extension](https://trackandtrace.tools/extension)
- [Start your free 30-day T3+ trial](https://dash.trackandtrace.tools)

<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Chrome Extension : CSV Form Fill">
