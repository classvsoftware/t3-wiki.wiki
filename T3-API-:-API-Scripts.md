> [!IMPORTANT]
> This wiki is migrating to **[wiki.trackandtrace.tools](https://wiki.trackandtrace.tools)**.
> Please visit the new site for the latest documentation.

- [API Scripts](#api-scripts)
  - [Running Python Scripts with UV](#running-python-scripts-with-uv)
    - [Inline Packages](#inline-packages)
    - [Virtual Environments](#virtual-environments)
  - [T3 Python Libraries](#t3-python-libraries)
    - [t3api](#t3api)
    - [t3api-utils](#t3api-utils)
    - [t3py](#t3py)
- [Next Steps](#next-steps)

---

## API Scripts

### Running Python Scripts with UV

[<img alt="T3 Scripts" src="https://img.youtube.com/vi/GjHhyuLTh20/0.jpg" width="600px">](https://www.youtube.com/watch?v=GjHhyuLTh20)

[*T3 Scripts*](https://www.youtube.com/watch?v=GjHhyuLTh20)

#### Inline Packages

[Declaring script dependencies](https://docs.astral.sh/uv/guides/scripts/#declaring-script-dependencies)

This lets you declare your dependencies at the top of the script using special comments. When run with `uv run example.py`, uv automatically resolves and installs those dependencies in an isolated environment.

```python
  #!/usr/bin/env python3
  # /// script
  # requires-python = ">=3.8"
  # dependencies = [
  #     "t3api_utils",
  # ]
  # ///


  from t3api_utils.main.utils import get_authenticated_client_or_error, pick_license

  get_authenticated_client_or_error()

  license = pick_license(api_client=api_client)
```

#### Virtual Environments

You can install dependencies into a standard Python virtual environment managed by `uv venv`:

```bash
uv venv
source .venv/bin/activate
uv pip install t3api-utils
python example.py
```

```python
  from t3api_utils.main.utils import get_authenticated_client_or_error, pick_license

  get_authenticated_client_or_error()

  license = pick_license(api_client=api_client)
```

### T3 Python Libraries

T3 supports various Python packages to make using the API easier:

#### t3api

[t3api GitHub repository](https://github.com/classvsoftware/t3api-python)

`t3api` is a wrapper around the entire T3 API. It allows you to authenticate and send requests in a structured way without needing to manually build HTTP requests.

#### t3api-utils

[t3api-utils GitHub repository](https://github.com/classvsoftware/t3api-python-utils)

`t3api-utils` is a collection of pre-built utilities for solving common patterns. Utilities include automatic authentication, license selection, and loading entire collections in parallel.

The documentation for this library is located [here](https://classvsoftware.github.io/t3api-python-utils/)

#### t3py

[t3py GitHub repository](https://github.com/classvsoftware/t3py)

`t3py` is a command line program with prebuilt commands. It can be run with `t3py [<command_name>]`.

---

## Next Steps

- Refer to the [T3 API documentation](https://trackandtrace.tools/api) to explore all the available endpoints.
- Most API endpoints require a [T3+ subscription](./T3+). If you don't have a T3+ subscription, you can [sign up here](https://dash.trackandtrace.tools).



<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 API : API Scripts">
