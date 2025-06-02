- [Getting Started with the T3 API](#getting-started-with-the-t3-api)
- [Postman](#postman)
- [API Scripts](#api-scripts)
  - [Learning to use the Command Line](#learning-to-use-the-command-line)
    - [Navigating Directories](#navigating-directories)
    - [Platform-Specific Tips](#platform-specific-tips)
    - [Common Issues](#common-issues)
  - [Setting up your environment](#setting-up-your-environment)
    - [Installing Python](#installing-python)
  - [Download the check script](#download-the-check-script)
    - [Option 1: Download the check script from the command line](#option-1-download-the-check-script-from-the-command-line)
    - [Option 2: Download the check script manually](#option-2-download-the-check-script-manually)
  - [Set your terminal location](#set-your-terminal-location)
    - [Virtual Environment (Recommended)](#virtual-environment-recommended)
    - [Installing Python Libraries](#installing-python-libraries)
  - [Learning to run Python scripts](#learning-to-run-python-scripts)
  - [Running the check script](#running-the-check-script)
- [Next Steps](#next-steps)

**NOTE:** Scripting for the T3 API has a *huge* update in the works, stay tuned!

## Getting Started with the T3 API

There are three common methods of using the T3 API: 
1. [Postman](#postman): an API platform used for designing, building, testing, and documenting APIs
2. [API Scripts](#api-scripts): talking to the API using a programming language like Python
3. [API Reports](./T3-API-:-Reports-and-Spreadsheet-Sync.md): configuring a spreadsheet to load and refresh API reports automatically

**Note:** The T3 API offers some free endpoints, but most will require a [T3+ subscription](https://dash.trackandtrace.tools).

## Postman

T3 has a public workspace set up on Postman: [https://www.postman.com/track-trace-tools/t3-api/overview](https://www.postman.com/track-trace-tools/t3-api/overview)

This Postman workspace was generated from the T3 OpenAPI spec, found here: [https://api.trackandtrace.tools/v2/spec/openapi.json](https://api.trackandtrace.tools/v2/spec/openapi.json)

There is an example Postman Flow which demonstrates how you can go about authenticating and reading data from the API via Postman: [https://www.postman.com/track-trace-tools/t3-api/flow/680a542024c4ab0040f2bb99](https://www.postman.com/track-trace-tools/t3-api/flow/680a542024c4ab0040f2bb99)

## API Scripts

You only need a basic knowledge of using the command line to run T3 API scripts. This knowledge can be picked up very quickly.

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

- Type `python3 --version` and press Enter. You should see a version number like `Python 3.x.x`.
- If you see an error, install Python from [python.org](https://www.python.org).

<img alt="Checking python version" src="./images/api/version.gif"  width="600px">

### Download the check script

Once you have Python installed and configured, let's test to see if you have everything working properly. The T3 Examples repository has a script that checks to see if you have everything set up properly.

#### Option 1: Download the check script from the command line

Running this `curl` will download the file into the current terminal directory/folder:

`curl -L -o api_check.py https://raw.githubusercontent.com/classvsoftware/t3-api-examples/refs/heads/master/api_check.py`

#### Option 2: Download the check script manually

You can [find the check script here](https://github.com/classvsoftware/t3-api-examples/blob/master/api_check.py), and download it by clicking "download raw file".

### Set your terminal location

Open a terminal in the same folder as your script file. Instructions for easily doing this [can be found here](#navigating-directories).

#### Virtual Environment (Recommended)

A Python virtual environment is just a container to install Python packages into. It's not strictly required, but it's recommended, and some operating systems like OS X require it.

The following commands create a virtual environment next to your script file, and activates it. Run them in order.


1) Create a virtual environment named "venv":

    `python3 -m venv ./venv`

2) Activate the virtual environment;

    `source ./venv/bin/activate`

<img alt="Activating virtual environment" src="./images/api/venv.gif"  width="600px">

**NOTE:** You will need to reactiveate the virtual environment with `source ./venv/bin/activate` every time you open up a terminal.

#### Installing Python Libraries

Once you have Python installed, you will also need the `requests` library to send requests to the API.

Run `pip3 install requests` to install the library. If you are using a virtual environment, [ensure it is activated](#virtual-environment-recommended) before running this command.

**Tip:** You might see `error: externally-managed-environment` on OSX. This just means you need to create a "virtual environment" for Python. 

<img alt="Installing requests library" src="./images/api/install.gif"  width="600px">

### Learning to run Python scripts

Running Python scripts will take the following form: `python3 [script filename] [extra stuff afterwards]`. For example, `python3 example_script.py --flag1=FLAG1VALUE --flag2=FLAG2value`

You're not expected to know this format, all the scripts in the example repository will tell you how to run them and provide detailed messages on how to fix problems.

To ask a script how it should be run, use the `--help` flag. For example, `python3 api_check.py --help`.

The response will be something like this:
```
usage: api_check.py [-h] --hostname HOSTNAME --username USERNAME

Check API access configuration for Track and Trace Tools.

options:
  -h, --help           show this help message and exit
  --hostname HOSTNAME  The hostname of the Track and Trace Tools API (e.g., mo.metrc.com). This is required to target the correct server. Example: --hostname=mo.metrc.com
  --username USERNAME  Username for authentication with the Track and Trace Tools API. This should be a valid email or user identifier for the account. Example: --username=user@example.com
```

So in this case, the correct format would be `python3 api_check.py --hostname=mo.metrc.com --username=user@example.com`

All the scripts in the [examples repository](https://github.com/classvsoftware/t3-api) include help documentation that describing how the script should be run.

<img alt="Using script help" src="./images/api/help.gif"  width="600px">

### Running the check script

Run the check script you downloaded to test if your credentials can access the API.

If everything is normal, you will see `You successfully authenticated with the T3 API`. The output will also indicate if your Metrc username is registered for T3+.

<img alt="Successful check script" src="./images/api/success_check_script.gif"  width="600px">

## Next Steps

- Refer to the [T3 API documentation](https://trackandtrace.tools/api) to explore all the available endpoints.
- Most API endpoints require a [T3+ subscription](./T3+). If you don't have a T3+ subscription, you can [sign up here](https://dash.trackandtrace.tools).

<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 API : Getting Started">
