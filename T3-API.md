- [Introduction](#introduction)
  - [Motivation](#motivation)
  - [Metrc API vs T3 API](#metrc-api-vs-t3-api)
- [Getting Started](#getting-started)
  - [Learning to use the Command Line](#learning-to-use-the-command-line)
    - [Navigating Directories](#navigating-directories)
    - [Platform-Specific Tips](#platform-specific-tips)
    - [Common Issues](#common-issues)
  - [Setting up your environment](#setting-up-your-environment)
    - [Installing Python](#installing-python)
    - [Installing Python Libraries](#installing-python-libraries)
  - [Download the check script](#download-the-check-script)
  - [Learning to run Python scripts](#learning-to-run-python-scripts)
  - [Running the check script](#running-the-check-script)
- [Google Sheet Sync](#google-sheet-sync)
- [Next steps](#next-steps)

## Introduction

The T3 API allows you to talk to metrc.com with HTTP requests. Using just a metrc.com login, you can load all your Metrc data or perform compliance tasks like creating harvests, transfers, or packages.

The T3 API is completely separate from the Metrc API.

### Motivation

**Empower Metrc users.** Metrc users should be able to easily load all their Metrc data and automate compliance tasks that otherwise would require a lot of clicking and typing.

**Eliminate API restrictions.** The T3 API is capable of performing *any* task in Metrc, including tasks that the Metrc API does not support.

**Offer the best documentation.** APIs are hard to use, so T3 has extremely [high quality API documentation](https://trackandtrace.tools/api).

**Support interoperability.** The T3 API uses an [OpenAPI specification](https://api.trackandtrace.tools/v2/spec/openapi.json), so [tools like Postman can use the APi out of the box](https://learning.postman.com/docs/integrations/available-integrations/working-with-openAPI/).

**Offer beginners an on-ramp.** The T3 API has a [rich collection of examples](https://github.com/classvsoftware/t3-api) showing how to use the API.

### Metrc API vs T3 API

To use the Metrc API, you need the following:
- A metrc.com login
- A generated Metrc API key 
- A third party integrator API key
- A Metrc Connect subscription
  
The Metrc API cannot perform all needed tasks for compliance purposes, and it cannot return all data that is available via the metrc.com web interface.

To use the T3 API, you need the following:
- A metrc.com login
- A T3+ subscription

The T3 API can perform any task that is available to you on the metrc.com web interface

## Getting Started

To take advantage of the T3 API, one only needs a basic knowledge of using the command line and running scripts. This knowledge can be picked up very quickly.

**Note:** The T3 API offers some free endpoints, but most will require a [T3+ subscription](https://dash.trackandtrace.tools).

### Learning to use the Command Line

The command line, also called the terminal or shell, is an interface that lets you interact with your computer using text commands. It’s especially useful for running programs like Python without needing a graphical interface.

- **Windows**: Command Prompt (or PowerShell/Windows Terminal for more advanced usage).
  - Press `Win + R`, type `cmd`, and hit Enter for Command Prompt.
  - Alternatively, search for "PowerShell" or "Windows Terminal" and open it.
- **macOS**: Terminal app.
  - Press `Command + Space` to open Spotlight Search, type "Terminal," and press Enter.
- **Linux**: Terminal (built-in for most distributions).
  - Use the `Ctrl + Alt + T` shortcut, or find "Terminal" in your application menu.

#### Navigating Directories

To run a Python script, you need to be in the directory (also known as a "folder") where the script is stored. It's easiest to just open a terminal directly in the same folder you’re browsing. Here’s how to do it on each major operating system.

- Windows
  - **Option 1: File Explorer Option**:  
     1) In Windows 10/11, navigate to the folder in **File Explorer**.
     2) Hold down the **Shift** key and **right-click** in the folder.
     3) Select **Open PowerShell window here** or **Open Command Window here** (depending on your system settings).

  - **Option 2: File Explorer Address Bar**:
     1) In **File Explorer**, click the folder path in the **address bar**.
     2) Type `cmd` for Command Prompt or `powershell` for PowerShell, then press **Enter**.
     3) This will open the specified terminal directly in the current folder.

  - **Option 3: Windows Terminal (PowerShell/Command Prompt)**:
     1) Install **Windows Terminal** from the Microsoft Store if not already installed.
     2) Follow the same **Shift + Right-click** steps, then select **Open in Windows Terminal**.

- macOS
  - **Option 1: Finder Context Menu**:
     1) Open **Finder** and navigate to the desired folder.
     2) **Right-click** (or **Control + click**) in the folder.
     3) Select **New Terminal at Folder** (available in macOS Catalina and later).
        - If this option doesn’t appear, enable it from **System Preferences > Keyboard > Shortcuts** under **Services**.

  - **Option 2: Terminal Command**:
     1) Open **Terminal** (Applications > Utilities > Terminal).
     2) Type `cd ` (note the space after `cd`).
     3) Drag and drop the folder from Finder into the Terminal window, then press **Enter** to change to that directory.

- Linux
  - **Option 1: File Manager Context Menu**:
     1) In **GNOME (Ubuntu)** or **KDE (Plasma)** environments, right-click in the folder.
     2) Select **Open in Terminal** from the context menu.
     3) Some distributions may require enabling this feature in **File Manager** settings.

  - **Option 2: Nautilus Quick Shortcut**:
     1) In **Nautilus** (the default file manager for many Linux distributions), open the file manager and navigate to your folder.
     2) Press **Ctrl + Alt + T** to open a terminal in the current directory.

  - **Option 3: Address Bar**:
     1) In some Linux file managers, you can also type `terminal` or `gnome-terminal` in the **address bar** to open a terminal.


#### Platform-Specific Tips

- **Windows**: You may need to use `py script_name.py` if `python` or `python3` doesn’t work. This launches the latest installed Python version.
- **macOS/Linux**: The command `python3` may be needed if `python` points to Python 2.

#### Common Issues

- **"Python is not recognized as an internal or external command"**: This error means Python isn’t in your PATH. Refer to step 7.
- **Permissions Errors**: In macOS/Linux, use `chmod +x script_name.py` to give execute permissions, if needed.

### Setting up your environment

For beginners, I recommend using [Python](https://www.python.org/) to interact with the T3 API. All the [T3 example scripts]([https:](https://github.com/classvsoftware/t3-api-examples)) are written in Python.

#### Installing Python

[Official Python getting started guide](https://www.python.org/about/gettingstarted/)

Before running any Python script, verify that Python is installed.

- Type `python --version` or `python3 --version` and press Enter. You should see a version number like `Python 3.x.x`.
- If you see an error, install Python from [python.org](https://www.python.org).

#### Installing Python Libraries

Once you have Python installed, you will also need the `requests` library to send requests to the API.

Run `pip install requests` to install the library.

### Download the check script

Once you have Python installed and configured, let's test to see if you have everything working properly. The T3 Examples repository has a script that checks to see if you have everything set up properly.

You can [find the check script here](https://github.com/classvsoftware/t3-api-examples/blob/master/api_check.py), and download it by clicking "download raw file".

### Learning to run Python scripts

Running Python scripts will take the following form: `python [script filename] [extra stuff afterwards]`. For example, `python example_script.py --flag1=FLAG1VALUE --flag2=FLAG2value`

You're not expected to know this format, all the scripts in the example repository will tell you how to run them and provide detailed messages on how to fix problems.

To ask a script how it should be run, use the `--help` flag. For example, `python api_check --help`.

The response will be something like this:
```
usage: api_check.py [-h] --hostname HOSTNAME --username USERNAME

Check API access configuration for Track and Trace Tools.

options:
  -h, --help           show this help message and exit
  --hostname HOSTNAME  The hostname of the Track and Trace Tools API (e.g., mo.metrc.com). This is required to target the correct server. Example: --hostname=mo.metrc.com
  --username USERNAME  Username for authentication with the Track and Trace Tools API. This should be a valid email or user identifier for the account. Example: --username=user@example.com
```

So in this case, the correct format would be `python api_check.py --hostname=mo.metrc.com --username=user@example.com`

All the scripts in the [examples repository](https://github.com/classvsoftware/t3-api) include help documentation that describing how the script should be run.

### Running the check script

Run the check script you downloaded to test if your credentials can access the API.

If everything is normal, you will see `API access is configured correctly.`.

## Google Sheet Sync

TODO

## Next steps

You can find a list of the free endpoints [here](https://api.trackandtrace.tools/v2/docs/#/Free);

Refer to the [T3 API Documentation](https://trackandtrace.tools/api) and the [T3 API Examples]((https://github.com/classvsoftware/t3-api)) to explore what else is possible with the T3 API.