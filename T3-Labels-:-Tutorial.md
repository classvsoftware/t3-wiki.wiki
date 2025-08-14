- [TODO](#todo)
- [Screenshot](#screenshot)
- [PDF link](#pdf-link)
  - [Checklist](#checklist)
  - [Accessing the T3 Label Studio](#accessing-the-t3-label-studio)
  - [Generating a Blank Label](#generating-a-blank-label)
  - [Understanding Label Templates](#understanding-label-templates)
  - [Enabling Debug Borders](#enabling-debug-borders)
  - [Changing Padding](#changing-padding)
    - [Named Tempaltes](#named-tempaltes)
    - [Changing the Template Config with AI](#changing-the-template-config-with-ai)
    - [Saved Templates and Layouts - T3+ Only](#saved-templates-and-layouts---t3-only)
  - [Next Steps](#next-steps)

---

## Introduction

In this tutorial, we'll cover all the steps needed to create a custom label using the [T3 Label Studio](./T3-Chrome-Extension-:-Label-Studio). The following concepts will be covered:

- Creating a new thermal label template
- Using a barcode in a label layout
- Adding and styling text in a label layout
- Adding a logo in a label layout
- Using Metrc package data in a label

Here's the label we're creating:

# TODO
# Screenshot
# PDF link

3x1


---
## Checklist

You'll need the following:

1. **Printer**: a laser, inkjet, or thermal printer. This tutorial will use a thermal printer, but as you will see, the T3 label platform can seamlessly move in between labels. The printer should be connected to your computer and have drivers installed.
2. **Labels**: thermal labels, a label sheet (like Avery labels), or even a piece of printer paper will work.
3. **T3 Extension**: install the [T3 extension](./T3-Chrome-Extension) and login to Metrc

The following aren't strictly necessary, but if you don't have them you'll have to skip a few valuable tutorial steps:
1. **Package permissions**: Ability to view packages for a Metrc license.
2. **T3+ subscription**: Enables you to automatically load data from the [T3 API](./T3-API) via the [T3 Label Studio](./T3-Chrome-Extension-:-Label-Studio).

**NOTE**: if you don't have a T3+ subscription, your labels will render with a T3 watermark applied.


---
## Accessing the T3 Label Studio

The [T3 Label Studio](./T3-Chrome-Extension-:-Label-Studio) can be accessed via the T3 toolbar menu in the bottom right, shown below.

  <img alt="Acccessing the T3 Label Studio" src="./files/images/labels/tutorial/label-studio-button.png"  width="600px">

  *Acccessing the T3 Label Studio*

The label studio has two vertical panes. The left pane is for configuring your label, and the right pane displays the generated PDF.

  <img alt="T3 Label Studio panes" src="./files/images/labels/tutorial/label-studio-panes.png"  width="600px">

  *T3 Label Studio panes*

The left pane has multiple tabs, each of which controls a different part of your label.

- The **Template** tab controls what kind of labels you're printing on.
- The **Layout** tab defines how label content is arranged.
- The **Label Data** tab provides the list of data. Each item corresponds to one tag. You can load data from CSV or select Metrc objects like packages, plants, or transfers.
- The **Default Data** tab includes values shared across all labels.
- The **Built-in Data** tab includes values provided by T3.
- The **Images** tab manages images used in labels.
- The **Settings** tab controls how your labels are printed.
- The **Import/Export** tab allows you to export a label's configuration to file, or load an exported configuration from file.

In general, you will be primarily using the **Template**, **Layout**, and **Label Data** tabs.


---
## Generating a Blank Label

Under the **Home** tab, click the **START FRESH** button. This does three things:

- Selects a 3x1 thermal label template
- Selects a blank layout
- Sets the label data to a single empty value

You'll see a blank label automatically render:

  <img alt="Starter blank label" src="./files/images/labels/tutorial/starter-blank-label.png"  width="600px">

  *Starter blank label*


---
## Understanding Label Templates

Click into the **TEMPLATE** tab to inspect the template config for our 3x1 label:

  <img alt="3x1 template parameters" src="./files/images/labels/tutorial/3x1-template-parameters.png"  width="600px">

  *3x1 template config*

This config controls the *label* dimensions, the *page* dimensions, and the arrangement of labels on each page. The distinction between *label* and *page* can be confusing. Recall that we're printing a collection of labels:

- The **label** is the individual rectangle, usually an adhesive sticker.
- The **page** is how those stickers are arranged and fed into the printer.
  - For thermal labels, the label size and the page size are the same.
  - For label sheets (Avery address labels, for example) a page will contain multiple labels in rows and columns. (T3 automatically breaks sets of labels into pages for you.)

For this tutorial, we're using a thermal label, so we're essentially treating the page and the label as the same thing. There are no margins, no gaps, one column, and one row.


---
## Enabling Debug Borders

While you're building your labels, T3 can draw the borders of everything in your label to help you visualize how everything is being laid out. Next to the GENERATE PDF button, check the **Draw borders** box, and the blank label will re-render with the borders of the printable area drawn with a box.

  <img alt="Blank 3x1 label with debug borders enabled" src="./files/images/labels/tutorial/debug-borders.png"  width="600px">

  *Blank 3x1 label with debug borders enabled*

Once your label is ready, you can uncheck the box to remove


---
## Changing Padding

Currently, we can see that the preselected label padding is 0.125 inch (or 1/8 inch). We'd like to use a bit more space, so let's change it to .0625 inch (1/16 inch).

### Named Tempaltes

With the new padding, we're creating a new template, so let's give it a new name: **3x1 thermal labels - thin padding**. Names are optional, but they will help you distingish any templates you create


### Changing the Template Config with AI

You can manually adjust these values, or you can use T3's AI to make the changes for you.

  <img alt="Changing a template's padding with AI" src="./files/images/labels/tutorial/ai-template-padding.png"  width="600px">

  *Changing a template's padding with AI*

When using the T3 AI integration, be as specific as possible. The AI is given context on what your current template configuration is, as well as what the available parameters are, so it should understand values and field names you refer to even if they don't exactly match.

*As with all AI models, your mileage may vary*

### Saved Templates and Layouts - T3+ Only

T3+ will automatically save any **named** templates and layouts. The name is used as a unique identifier for that template or layout.

- If you have set a name for a template or layout, T3 will save your config each time a PDF is successfully generated. Saving is automatic and will overwrite previous config settings.
- Layouts and templates are saved **separately**, with separate names.
- Saved templates and layouts will be available in the **starter template** or **starter layout** autocomplete dropdowns.
- Saved templates and layouts will only be accessible by Metrc users who also have access to that license.
- If you don't want to save your templates or layouts, just don't provide a name.
- If you want to copy or fork a layout or template, just change or add to the name: add "copy" or "v2" for example. The layouts and templates will start saving to that new name, and the configs saved under the old name will remain unchanged.

---

## Next Steps

- [Learn to print your label PDFs](./T3-Labels-:-Printing-Label-PDFs)
- [Print a sample PDF](./T3-Labels-:-Generating-Label-PDFs)


<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 Labels">
