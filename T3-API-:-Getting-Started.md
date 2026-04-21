> [!IMPORTANT]
> This wiki is migrating to **[wiki.trackandtrace.tools](https://wiki.trackandtrace.tools)**.
> Please visit the new site for the latest documentation.

- [Getting Started with the T3 API](#getting-started-with-the-t3-api)
  - [Setting Up Python](#setting-up-python)
  - [T3 Python Libraries](#t3-python-libraries)
  - [Postman](#postman)
- [Next Steps](#next-steps)

---

## Getting Started with the T3 API

There are three common methods of using the T3 API:
1. [API Reports](./T3-API-:-Reports-and-Spreadsheet-Sync): configuring a spreadsheet to load and refresh API reports automatically. This does not require any code.
2. [API Scripts](./T3-API-:-API-Scripts): talking to the API using a programming language like Python
3. [Postman](#postman): an API platform used for designing, building, testing, and documenting APIs

**Note:** The T3 API requires a [T3+ subscription](https://dash.trackandtrace.tools) for most endpoints.

### Setting Up Python

To talk to the T3 API with Python scripts, you'll need to do some setup. Refer to the [Setting Up Python](./T3-API-:-Setting-Up-Python) guide for details.

### T3 Python Libraries

You do not have to write Python scripts from scratch. T3 has a number of Python libraries to assist you in authentication, data loading, and analysis. [Learn more here](./T3-API-:-API-Scripts#t3-python-libraries)

### Postman

T3 has a public workspace set up on Postman: [https://www.postman.com/track-trace-tools/t3-api/overview](https://www.postman.com/track-trace-tools/t3-api/overview)

This Postman workspace was generated from the T3 OpenAPI spec, found here: [https://api.trackandtrace.tools/v2/spec/openapi.json](https://api.trackandtrace.tools/v2/spec/openapi.json)

There is an example Postman Flow which demonstrates how you can go about authenticating and reading data from the API via Postman: [https://www.postman.com/track-trace-tools/t3-api/flow/680a542024c4ab0040f2bb99](https://www.postman.com/track-trace-tools/t3-api/flow/680a542024c4ab0040f2bb99)

---

## Next Steps

- Learn how to [set up your Python environment](./T3-API-:-Setting-Up-Python)
- Refer to the [T3 API documentation](https://trackandtrace.tools/api) to explore all the available endpoints.
- Most API endpoints require a [T3+ subscription](./T3+). If you don't have a T3+ subscription, you can [sign up here](https://dash.trackandtrace.tools).



<img src="https://api.trackandtrace.tools/log/ga?page_title=T3 API : Getting Started">
