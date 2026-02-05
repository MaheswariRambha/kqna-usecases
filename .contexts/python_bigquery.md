### Run BigQuery Python Quickstart Sample

Source: https://github.com/googleapis/python-bigquery/blob/main/samples/snippets/README.rst

Executes the `quickstart.py` script, which serves as a basic example to demonstrate initial interaction with the Google BigQuery API using the Python client library. This sample is typically used to verify the setup.

```bash
$ python quickstart.py
```

--------------------------------

### Run BigQuery Python Simple Application Sample

Source: https://github.com/googleapis/python-bigquery/blob/main/samples/snippets/README.rst

Executes the `simple_app.py` script, showcasing a straightforward BigQuery application. This sample provides a slightly more complex example than the quickstart, illustrating common BigQuery operations.

```bash
$ python simple_app.py
```

--------------------------------

### Clone Google Cloud Python Samples Repository

Source: https://github.com/googleapis/python-bigquery/blob/main/scripts/readme-gen/templates/install_deps.tmpl.rst

Clones the official Google Cloud Platform's Python documentation samples repository from GitHub. This repository contains various sample applications and code snippets for interacting with Google Cloud services.

```bash
$ git clone https://github.com/GoogleCloudPlatform/python-docs-samples.git
```

--------------------------------

### Install Python Project Dependencies

Source: https://github.com/googleapis/python-bigquery/blob/main/scripts/readme-gen/templates/install_deps.tmpl.rst

Installs all required Python packages listed in the 'requirements.txt' file into the currently active virtual environment. This command ensures that all necessary libraries and their specific versions for running the samples are available.

```bash
$ pip install -r requirements.txt
```

--------------------------------

### Update `google-cloud-bigquery` Installation for `bqstorage` Extra

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

This snippet demonstrates the updated `pip install` command for the `google-cloud-bigquery` library. The `bqstorage` extra is now a no-op and should be omitted from the installation command, simplifying dependency management.

```bash
$ pip install google-cloud-bigquery[bqstorage]
```

```bash
$ pip install google-cloud-bigquery
```

--------------------------------

### Clone Google Cloud Python Samples Repository

Source: https://github.com/googleapis/python-bigquery/blob/main/samples/snippets/README.rst

Clones the `python-docs-samples` repository from GitHub, which contains the BigQuery Python samples and other Google Cloud Python documentation examples. This is the first step to get the sample code locally.

```bash
$ git clone https://github.com/GoogleCloudPlatform/python-docs-samples.git
```

--------------------------------

### Update BigQuery client library installation for `bqstorage` extra

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

The `bqstorage` extra for `google-cloud-bigquery` is now a no-op in version 3.x and should be omitted during installation. This snippet shows the command line change from including the extra to installing the base package.

```shell
$ pip install google-cloud-bigquery[bqstorage]
```

```shell
$ pip install google-cloud-bigquery
```

--------------------------------

### Install Python Sample Dependencies

Source: https://github.com/googleapis/python-bigquery/blob/main/samples/snippets/README.rst

Installs all required Python packages and libraries for the BigQuery samples. Dependencies are specified in the `requirements.txt` file, ensuring all necessary components are available for running the sample applications.

```bash
$ pip install -r requirements.txt
```

--------------------------------

### BigQuery Python Benchmark Invocation with All Flags

Source: https://github.com/googleapis/python-bigquery/blob/main/benchmark/README.md

This example demonstrates how to invoke the BigQuery benchmark script with a comprehensive set of flags. It includes specifying the number of reruns, a custom project ID, a destination BigQuery table, enabling table creation, and adding multiple custom key-value tags for detailed result categorization.

```python
python benchmark.py \
  --reruns 5 \
  --projectid test_project_id \
  --table logging_project_id.querybenchmarks.measurements \
  --create_table \
  --tag source:myhostname \
  --tag somekeywithnovalue \
  --tag experiment:special_environment_thing
```

--------------------------------

### Create and Activate Python Virtual Environment

Source: https://github.com/googleapis/python-bigquery/blob/main/scripts/readme-gen/templates/install_deps.tmpl.rst

Creates a new isolated Python virtual environment named 'env' and then activates it. A virtual environment helps manage project-specific dependencies without interfering with the global Python installation, ensuring a clean and reproducible development environment.

```bash
$ virtualenv env
$ source env/bin/activate
```

--------------------------------

### Install BigQuery Python Client on Mac/Linux

Source: https://github.com/googleapis/python-bigquery/blob/main/README.rst

Instructions for installing the Google BigQuery Python client library and setting up a virtual environment on macOS or Linux using pip. This ensures isolated dependencies.

```console
pip install virtualenv
virtualenv <your-env>
source <your-env>/bin/activate
<your-env>/bin/pip install google-cloud-bigquery
```

--------------------------------

### BigQuery Python Benchmark Invocation with Shell Substitutions

Source: https://github.com/googleapis/python-bigquery/blob/main/benchmark/README.md

This example illustrates a more dynamic invocation of the BigQuery benchmark script, utilizing shell environment variables and command substitutions. It automatically populates benchmark parameters like the destination table name, origin hostname, current Git branch, and the latest commit hash, making benchmark runs easily traceable to their source environment.

```python
python benchmark.py \
  --reruns 5 \
  --table $BENCHMARK_TABLE \
  --tag origin:$(hostname) \
  --tag branch:$(git branch --show-current) \
  --tag latestcommit:$(git log --pretty=format:'%H' -n 1)
```

--------------------------------

### Install PyAudio with PortAudio paths on macOS

Source: https://github.com/googleapis/python-bigquery/blob/main/scripts/readme-gen/templates/install_portaudio.tmpl.rst

This command addresses a common installation error on macOS where `pip install pyaudio` fails to locate `portaudio.h`. It explicitly provides the include and library paths for PortAudio during the PyAudio installation process, ensuring successful compilation.

```shell
pip install --global-option='build_ext' \
    --global-option='-I/usr/local/include' \
    --global-option='-L/usr/local/lib' \
    pyaudio
```

--------------------------------

### Install BigQuery Python Client on Mac/Linux

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/README.rst

Instructions to install the Google BigQuery Python client library and set up a virtual environment on Mac or Linux systems using pip, ensuring isolated dependencies.

```console
pip install virtualenv
virtualenv <your-env>
source <your-env>/bin/activate
<your-env>/bin/pip install google-cloud-bigquery
```

--------------------------------

### Install BigQuery Python Client on Windows

Source: https://github.com/googleapis/python-bigquery/blob/main/README.rst

Instructions for installing the Google BigQuery Python client library and setting up a virtual environment on Windows using pip. This method helps manage project dependencies without system conflicts.

```console
pip install virtualenv
virtualenv <your-env>
<your-env>\Scripts\activate
<your-env>\Scripts\pip.exe install google-cloud-bigquery
```

--------------------------------

### Install BigQuery Python Client on Windows

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/README.rst

Instructions to install the Google BigQuery Python client library and set up a virtual environment on Windows systems using pip, ensuring isolated dependencies.

```console
pip install virtualenv
virtualenv <your-env>
<your-env>\Scripts\activate
<your-env>\Scripts\pip.exe install google-cloud-bigquery
```

--------------------------------

### Install PortAudio on Debian/Ubuntu Linux

Source: https://github.com/googleapis/python-bigquery/blob/main/scripts/readme-gen/templates/install_portaudio.tmpl.rst

This command installs the PortAudio development libraries and Python development headers on Debian or Ubuntu Linux distributions using the `apt-get` package manager. These packages are essential prerequisites for building and running PyAudio applications on these systems.

```shell
apt-get install portaudio19-dev python-all-dev
```

--------------------------------

### Install Pre-Commit Hooks

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Command to install `pre-commit` hooks into the Git repository, which automates the execution of linters and formatters before each commit.

```bash
pre-commit install
```

--------------------------------

### Update `google-cloud-bigquery` Installation for `bignumeric_type` Extra

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

This snippet shows the revised `pip install` command for `google-cloud-bigquery`. The `bignumeric_type` extra has been removed because `BIGNUMERIC` type is now automatically supported, making the extra unnecessary.

```bash
$ pip install google-cloud-bigquery[bignumeric_type]
```

```bash
$ pip install google-cloud-bigquery
```

--------------------------------

### Install OpenTelemetry for BigQuery Python Client

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/README.rst

Installs the required PyPI packages to enable OpenTelemetry tracing capabilities for the Google BigQuery Python client, including the GCP Trace exporter.

```console
pip install google-cloud-bigquery[opentelemetry] opentelemetry-exporter-gcp-trace
```

--------------------------------

### Install OpenTelemetry Packages for BigQuery Python Client

Source: https://github.com/googleapis/python-bigquery/blob/main/README.rst

Command to install the necessary PyPI packages to enable OpenTelemetry tracing for the Google BigQuery Python client, including the GCP Trace exporter. This prepares the environment for observability.

```console
pip install google-cloud-bigquery[opentelemetry] opentelemetry-exporter-gcp-trace
```

--------------------------------

### Migrate Standard SQL type imports in Python

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

The internal organization of types has changed in `google-cloud-bigquery` 3.x. This Python example illustrates how to update import statements for standard SQL data types, moving them from the deprecated `google.cloud.bigquery_v2` module to the new `google.cloud.bigquery` and `google.cloud.bigquery.standard_sql` locations.

```python
from google.cloud.bigquery_v2 import StandardSqlDataType
from google.cloud.bigquery_v2.types import StandardSqlField
from google.cloud.bigquery_v2.types.standard_sql import StandardSqlStructType
```

```python
from google.cloud.bigquery import StandardSqlDataType
from google.cloud.bigquery.standard_sql import StandardSqlField
from google.cloud.bigquery.standard_sql import StandardSqlStructType
```

--------------------------------

### Run BigQuery Python Benchmark Script

Source: https://github.com/googleapis/python-bigquery/blob/main/benchmark/README.md

This command executes the main BigQuery benchmark script. It should be run from the directory containing `benchmark.py` to initiate the performance measurement process.

```python
python benchmark.py
```

--------------------------------

### Install PortAudio on macOS using Homebrew

Source: https://github.com/googleapis/python-bigquery/blob/main/scripts/readme-gen/templates/install_portaudio.tmpl.rst

This command installs the PortAudio library on macOS systems using the Homebrew package manager. PortAudio is a fundamental dependency for PyAudio, enabling audio streaming capabilities.

```shell
brew install portaudio
```

--------------------------------

### Install Python Development Headers on Debian/Ubuntu

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Command to install the `python-dev` package on Debian/Ubuntu systems, which is often required to resolve 'Python.h not found' errors during compilation.

```bash
sudo apt-get install python-dev
```

--------------------------------

### Update BigQuery client library installation for `bignumeric_type` extra

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

The `bignumeric_type` extra has been removed in `google-cloud-bigquery` 3.x because `BIGNUMERIC` type is now automatically supported. This snippet demonstrates the updated installation command, removing the no-longer-needed extra.

```shell
$ pip install google-cloud-bigquery[bignumeric_type]
```

```shell
$ pip install google-cloud-bigquery
```

--------------------------------

### Display BigQuery Python Benchmark Help Information

Source: https://github.com/googleapis/python-bigquery/blob/main/benchmark/README.md

This command shows detailed information about all available command-line flags for the BigQuery benchmark script. It provides a comprehensive overview of each flag's purpose, expected values, and default settings, assisting users in configuring their benchmark runs.

```python
python benchmark.py -h
```

--------------------------------

### Install Pandas and BigQuery Python Client for DataFrame Operations

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/pandas.rst

Instructions to install or upgrade the `pandas` library, either standalone or bundled with the `google-cloud-bigquery` client library, to enable seamless integration for DataFrame operations with BigQuery.

```bash
pip install --upgrade pandas
```

```bash
pip install --upgrade 'google-cloud-bigquery[pandas]'
```

--------------------------------

### Install PyArrow for Loading Pandas DataFrames to BigQuery

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/pandas.rst

Instructions to install or upgrade the `google-cloud-bigquery` client library with `pandas` and `pyarrow` dependencies. `pyarrow` is required for efficiently loading Pandas DataFrames into BigQuery tables.

```bash
pip install --upgrade google-cloud-bigquery[pandas,pyarrow]
```

--------------------------------

### Perform a SQL Query with BigQuery Python Client

Source: https://github.com/googleapis/python-bigquery/blob/main/README.rst

Example Python code to connect to Google BigQuery, execute a SQL query against a public dataset, and iterate through the results. This demonstrates basic data retrieval from BigQuery.

```python
from google.cloud import bigquery

client = bigquery.Client()

# Perform a query.
QUERY = (
    'SELECT name FROM `bigquery-public-data.usa_names.usa_1910_2013` '
    'WHERE state = "TX" '
    'LIMIT 100')
query_job = client.query(QUERY)  # API request
rows = query_job.result()  # Waits for query to finish

for row in rows:
    print(row.name)
```

--------------------------------

### Execute a BigQuery SQL Query with Python

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/README.rst

Demonstrates how to initialize the BigQuery client, execute a SQL query against a public dataset, and process the results in Python. This example fetches names from a US names dataset.

```python
from google.cloud import bigquery

client = bigquery.Client()

# Perform a query.
QUERY = (
    'SELECT name FROM `bigquery-public-data.usa_names.usa_1910_2013` '
    'WHERE state = "TX" '
    'LIMIT 100')
query_job = client.query(QUERY)  # API request
rows = query_job.result()  # Waits for query to finish

for row in rows:
    print(row.name)
```

--------------------------------

### Converting Legacy BigQuery Proto Objects to Dictionary (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

Illustrates how to convert legacy protocol buffer objects, such as `Model.TrainingRun`, into a JSON-compatible Python dictionary using the `to_dict()` method. This is useful for maintaining compatibility between `google-cloud-bigquery` 2.x and 3.x.

```python
from google.cloud.bigquery_v2 import Model

training_run: Model.TrainingRun = ...
training_run_dict = training_run.to_dict()
```

--------------------------------

### Create and Activate Python Virtual Environment

Source: https://github.com/googleapis/python-bigquery/blob/main/samples/snippets/README.rst

Creates a new isolated Python virtual environment named 'env' to manage project-specific dependencies without interfering with the system's Python installation. After creation, it activates the environment, making its Python and pip commands available.

```bash
$ virtualenv env
$ source env/bin/activate
```

--------------------------------

### Importing Legacy BigQuery Model Class (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

Demonstrates how to import the `Model` class from the legacy `google.cloud.bigquery_v2` package. This class is a subclass of `proto.Message` but is no longer actively maintained and may issue a warning upon import.

```python
from google.cloud.bigquery_v2 import Model  # a sublcass of proto.Message
```

--------------------------------

### Import Legacy BigQuery v2 Model Class

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

Demonstrates how to import the legacy `Model` class from `google.cloud.bigquery_v2`. This class is based on protocol buffers and is no longer actively maintained, issuing a warning upon import, but is provided for compatibility reasons.

```python
from google.cloud.bigquery_v2 import Model  # a sublcass of proto.Message
```

--------------------------------

### BigQuery Python Client 2.0.0 Python Version Requirement

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

Documents a breaking change introduced in the `google-cloud-bigquery` 2.0.0 release, which now requires Python 3.6 or higher. Older Python versions are no longer supported.

```APIDOC
google-cloud-bigquery 2.0.0+ requires Python 3.6+
```

--------------------------------

### JavaScript Redirect to Usage Documentation

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage.html

A simple client-side JavaScript snippet that redirects the browser to the main usage documentation page for the Google Cloud BigQuery Python client library. This is typically used as an entry point or a placeholder page to guide users to the relevant content.

```JavaScript
window.location.href = "./usage/index.html"
```

--------------------------------

### BigQuery Model and Client API Property Type Changes (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

Details the changes in return types for several properties of the `Model` class and related client methods (`Client.get_model`, `Client.update_model`, `Client.list_models`) in `google-cloud-bigquery` 2.0.

```APIDOC
Model.feature_columns: now returns `sequence[google.cloud.bigquery.standard_sql.StandardSqlField]`
Model.label_columns: now returns `sequence[google.cloud.bigquery.standard_sql.StandardSqlField]`
Model.model_type: now returns `string`
Model.training_runs: now returns `sequence[dict]` (as received from BigQuery REST API)
```

--------------------------------

### Convert Legacy BigQuery Model Training Run to Dictionary

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

Shows how to convert a legacy `Model.TrainingRun` protocol buffer object into a JSON-compatible dictionary using the `to_dict` method. This is recommended for maintaining compatibility between `google-cloud-bigquery` versions 2.x and 3.x when dealing with legacy types.

```python
from google.cloud.bigquery_v2 import Model

training_run: Model.TrainingRun = ...
training_run_dict = training_run.to_dict()
```

--------------------------------

### Accessing BigQuery GAPIC Enums (Python, After 2.0)

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

Demonstrates the updated import path for generated GAPIC enum types in `google-cloud-bigquery` version 2.0 and later. Enums are now located directly under `google.cloud.bigquery_v2.types`.

```python
from google.cloud.bigquery_v2 import types

distance_type = types.Model.DistanceType.COSINE
```

--------------------------------

### Breaking Change: BigQuery Storage and PyArrow Required Dependencies

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `google-cloud-bigquery-storage` and `pyarrow` libraries are now required dependencies for the `python-bigquery` client. Users must ensure these packages are installed to avoid runtime errors.

```APIDOC
Required Dependencies:
  google-cloud-bigquery-storage
  pyarrow
```

--------------------------------

### Delete a BigQuery Dataset (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Provides an example of how to permanently remove a BigQuery dataset and all its contents using the `delete_dataset` method.

```python
# [START bigquery_delete_dataset]
# Code from ../samples/delete_dataset.py
# [END bigquery_delete_dataset]
```

--------------------------------

### Accessing BigQuery GAPIC Enums (Python, Before 2.0)

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

Shows the previous import path for generated GAPIC enum types in `google-cloud-bigquery` versions prior to 2.0. Enums were accessed via `google.cloud.bigquery_v2.gapic.enums`.

```python
from google.cloud.bigquery_v2.gapic import enums

distance_type = enums.Model.DistanceType.COSINE
```

--------------------------------

### BigQuery Model Property Type Changes

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

Documents the changes in return types for several properties of the `Model` class in the BigQuery client library. This includes `feature_columns`, `label_columns`, `model_type`, and `training_runs`, specifying their new return types.

```APIDOC
Model.feature_columns: now returns a sequence of google.cloud.bigquery.standard_sql.StandardSqlField
Model.label_columns: now returns a sequence of google.cloud.bigquery.standard_sql.StandardSqlField
Model.model_type: now returns a string
Model.training_runs: now returns a sequence of dictionaries, as recieved from the BigQuery REST API
```

--------------------------------

### BigQuery Python Client 2.0.0 Storage Client Requirement

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

Documents a breaking change in the `google-cloud-bigquery` 2.0.0 release, requiring BigQuery Storage `>= 2.0.0`. This version drops support for `v1beta1` and `v1beta2` versions of the BigQuery Storage API, mandating the use of the `v1` API version.

```APIDOC
google-cloud-bigquery 2.0.0+ requires BigQuery Storage >= 2.0.0 (v1 API version only)
```

--------------------------------

### Pandas DataFrame to BigQuery Type Mapping Changes (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

Describes how pandas DataFrame columns with `datetime64[ns]` values are mapped to BigQuery data types when loading data, distinguishing between naive and timezone-aware datetime values.

```APIDOC
Pandas naive `datetime64[ns]` (without timezone) -> BigQuery `DATETIME`
Pandas timezone-aware `datetime64[ns, UTC]` -> BigQuery `TIMESTAMP`
```

--------------------------------

### Update Python Imports for Standard SQL Data Types

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

This snippet illustrates the new import paths for standard SQL data types in Python. Types like `StandardSqlDataType`, `StandardSqlField`, and `StandardSqlStructType` are now imported directly from `google.cloud.bigquery` or its `standard_sql` submodule, replacing the `_v2` module.

```python
from google.cloud.bigquery_v2 import StandardSqlDataType
from google.cloud.bigquery_v2.types import StandardSqlField
from google.cloud.bigquery_v2.types.standard_sql import StandardSqlStructType
```

```python
from google.cloud.bigquery import StandardSqlDataType
from google.cloud.bigquery.standard_sql import StandardSqlField
from google.cloud.bigquery.standard_sql import StandardSqlStructType
```

--------------------------------

### Run All Sample Tests for Google Cloud BigQuery Python Library

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Navigate to the `samples/snippets` directory and execute `nox` to run all tests for the code samples. These tests are configured to run against a real Google Cloud Project.

```bash
cd samples/snippets
nox -s py-3.9
```

--------------------------------

### Set Up Python BigQuery Development Environment

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Instructions for forking and cloning the `python-bigquery` repository from GitHub, and configuring Git remotes to pull changes from the official `googleapis/python-bigquery` upstream repository.

```bash
cd ${HOME}
git clone git@github.com:USERNAME/python-bigquery.git hack-on-python-bigquery
cd hack-on-python-bigquery
git remote add upstream git@github.com:googleapis/python-bigquery.git
git fetch upstream
git merge upstream/main
```

--------------------------------

### Access BigQuery Model Distance Type (Before GAPIC Path Change)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

Illustrates the old import path for generated GAPIC enum types in `google-cloud-bigquery` prior to the 2.0.0 release. This path is no longer valid due to a breaking change in the module structure.

```python
from google.cloud.bigquery_v2.gapic import enums

distance_type = enums.Model.DistanceType.COSINE
```

--------------------------------

### Access BigQuery Model Distance Type (After GAPIC Path Change)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

Demonstrates the new import path for generated GAPIC enum types in `google-cloud-bigquery` 2.0.0 and later. Enums are now located under the `types` module, requiring adjustment of import statements.

```python
from google.cloud.bigquery_v2 import types

distance_type = types.Model.DistanceType.COSINE
```

--------------------------------

### BigQuery Benchmark Results Table Schema Definition

Source: https://github.com/googleapis/python-bigquery/blob/main/benchmark/README.md

This JSON schema defines the structure of the BigQuery table used for streaming and storing benchmarking results. It specifies fields such as group name, test name, custom tags (as a repeated record), the SQL query executed, detailed run metrics including various timestamps and row counts, and an overall event timestamp. This schema is designed to be compatible with benchmark results from different language clients, including Go.

```json
[
  {
    "name": "groupname",
    "type": "STRING"
  },
  {
    "name": "name",
    "type": "STRING"
  },
  {
    "name": "tags",
    "type": "RECORD",
    "mode": "REPEATED",
    "fields": [
      {
        "name": "key",
        "type": "STRING"
      },
      {
        "name": "value",
        "type": "STRING"
      }
    ]
  },
  {
    "name": "SQL",
    "type": "STRING"
  },
  {
    "name": "runs",
    "type": "RECORD",
    "mode": "REPEATED",
    "fields": [
      {
        "name": "errorstring",
        "type": "STRING"
      },
      {
        "name": "start_time",
        "type": "TIMESTAMP"
      },
      {
        "name": "query_end_time",
        "type": "TIMESTAMP"
      },
      {
        "name": "first_row_returned_time",
        "type": "TIMESTAMP"
      },
      {
        "name": "all_rows_returned_time",
        "type": "TIMESTAMP"
      },
      {
        "name": "total_rows",
        "type": "INTEGER"
      }
    ]
  },
  {
    "name": "event_time",
    "type": "TIMESTAMP"
  }
]
```

--------------------------------

### Run Python Sample from Command Line

Source: https://github.com/googleapis/python-bigquery/blob/main/scripts/readme-gen/templates/README.tmpl.rst

This snippet provides a command-line instruction for executing a Python sample. It's intended to be part of generated documentation, where `{{sample.file}}` would be replaced by the actual Python script's filename. The template also includes logic to optionally display the help output of the command, though only the execution command is shown here.

```Bash
$ python {{sample.file}}
```

--------------------------------

### Update Python Usage of SQL Type Kind Enum

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

This snippet demonstrates the updated way to reference SQL type kind enums in Python. The `TypeKind` enum, previously nested under `StandardSqlDataType`, has been renamed to `StandardSqlTypeNames` and is now directly accessible from `google.cloud.bigquery`.

```python
from google.cloud.bigquery_v2 import StandardSqlDataType

if field_type == StandardSqlDataType.TypeKind.STRING:
    ...
```

```python
from google.cloud.bigquery import StandardSqlTypeNames

if field_type == StandardSqlTypeNames.STRING:
    ...
```

--------------------------------

### Run BigQuery Python User Credentials Sample

Source: https://github.com/googleapis/python-bigquery/blob/main/samples/snippets/README.rst

Executes the `user_credentials.py` script, demonstrating how to authenticate with BigQuery using user credentials. This sample requires a client secrets file and can optionally launch a browser for authentication.

```bash
$ python user_credentials.py
```

```APIDOC
usage: user_credentials.py [-h] [--launch-browser] project

Command-line application to run a query using user credentials.

You must supply a client secrets file, which would normally be bundled with
your application.

positional arguments:
  project           Project to use for BigQuery billing.

optional arguments:
  -h, --help        show this help message and exit
  --launch-browser  Use a local server flow to authenticate.
```

--------------------------------

### Python Package Dependencies for Google Cloud BigQuery

Source: https://github.com/googleapis/python-bigquery/blob/main/samples/geography/requirements.txt

This list specifies the exact versions of Python packages required by the Google Cloud BigQuery client library. It includes conditional dependencies for different Python versions (e.g., `click`, `geopandas`, `Shapely`) to ensure proper functionality across various Python environments. These dependencies are typically installed via `pip` from a `requirements.txt` file.

```Python
attrs==25.3.0
certifi==2025.6.15
cffi==1.17.1
charset-normalizer==3.4.2
click===8.1.8; python_version == '3.9'
click==8.2.1; python_version >= '3.10'
click-plugins==1.1.1
cligj==0.7.2
db-dtypes==1.4.3
Fiona==1.10.1
geojso
n==3.2.0
geopandas===1.0.1; python_version <= '3.9'
geopandas==1.1.0; python_version >= '3.10'
google-api-core==2.25.1
google-auth==2.40.3
google-cloud-bigquery==3.34.0
google-cloud-bigquery-storage==2.32.0
google-cloud-core==2.4.3
google-crc32c==1.7.1
google-resumable-media==2.7.2
googleapis-common-protos==1.70.0
grpcio==1.73.0
idna==3.10
munch==4.0.0
mypy-extensions==1.1.0
packaging==25.0
pandas==2.3.0
proto-plus==1.26.1
pyarrow==20.0.0
pyasn1==0.6.1
pyasn1-modules==0.4.2
pycparser==2.22
pyparsing==3.2.3
python-dateutil==2.9.0.post0
pytz==2025.2
PyYAML==6.0.2
requests==2.32.4
rsa==4.9.1
Shapely===2.0.7; python_version == '3.9'
Shapely==2.1.1; python_version >= '3.10'
six==1.17.0
typing-extensions==4.14.0
typing-inspect==0.9.0
urllib3==2.5.0
```

--------------------------------

### Pandas DataFrame to BigQuery Load Type Mappings

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

Documents how pandas DataFrame `datetime64[ns]` values are mapped to BigQuery data types when loading data, specifically distinguishing between naive (without timezone information) and timezone-aware (UTC) datetime values.

```APIDOC
pandas naive datetime64[ns] -> BigQuery DATETIME
pandas timezone-aware datetime64[ns, UTC] -> BigQuery TIMESTAMP
```

--------------------------------

### BigQuery to Pandas DataFrame Type Mapping Changes (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

Documents the updated default data type mappings when reading BigQuery data into a pandas DataFrame using the `to_dataframe` method. This includes changes for `BOOLEAN`, `INT64`, `DATE`, and `TIME` types and notes the removal of `date_as_object`.

```APIDOC
BigQuery `BOOLEAN` -> pandas `boolean` dtype (previously `bool` or `object`)
BigQuery `INT64` -> pandas `Int64` dtype (previously `int64` or `float64`)
BigQuery `DATE` -> pandas `dbdate` dtype (from `db-dtypes`); maps to `object` if out of `pandas.Timestamp` range. `date_as_object` parameter removed.
BigQuery `TIME` -> pandas `dbtime` dtype (from `db-dtypes`)
```

--------------------------------

### Temporarily ignore type annotations for google-cloud-bigquery imports

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

With the introduction of type annotations in `google-cloud-bigquery` 3.x, static type checkers like `mypy` might report new errors. This Python snippet provides a short-term workaround by showing how to use a `# type: ignore` comment to suppress type checking for the library import.

```python
from google.cloud import bigquery  # type: ignore
```

--------------------------------

### Migrate `TypeKind` enum usage to `StandardSqlTypeNames` in Python

Source: https://github.com/googleapis/python-bigquery/blob/main/UPGRADING.md

The `TypeKind` enum, previously nested under `StandardSqlDataType`, has been renamed and re-located in `google-cloud-bigquery` 3.x. This Python snippet demonstrates the updated usage, showing how to reference SQL type names directly from `StandardSqlTypeNames` instead of the old nested path.

```python
from google.cloud.bigquery_v2 import StandardSqlDataType

if field_type == StandardSqlDataType.TypeKind.STRING:
    ...
```

```python
from google.cloud.bigquery import StandardSqlTypeNames

if field_type == StandardSqlTypeNames.STRING:
    ...
```

--------------------------------

### Temporarily Ignore `google-cloud-bigquery` Type Annotations in Python

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

This Python code snippet provides a temporary workaround for static type checker errors (e.g., `mypy`) that might arise after upgrading due to new type annotations in `google-cloud-bigquery`. It shows how to use a `# type: ignore` comment to suppress type checking for the import statement.

```python
from google.cloud import bigquery  # type: ignore
```

--------------------------------

### Build HTML Documentation for Google Cloud BigQuery Python Library

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Run the `nox` command to build the project's HTML documentation. This should be done when API or behavior modifications are made to keep documentation current and reflect bug fixes or new features.

```bash
nox -s docs
```

--------------------------------

### BigQuery to Pandas DataFrame Read Type Mappings

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/UPGRADING.md

Documents the updated default data type mappings when reading BigQuery data into a pandas DataFrame using the `to_dataframe` method. This includes changes for BOOLEAN, INT64, DATE, and TIME types, noting previous mappings and new dependencies like `db-dtypes`.

```APIDOC
BigQuery BOOLEAN -> pandas boolean dtype (previously bool/object)
BigQuery INT64 -> pandas Int64 dtype (previously int64/float64)
BigQuery DATE -> pandas dbdate dtype (from db-dtypes package), falls back to object if out of pandas.Timestamp range
BigQuery TIME -> pandas dbtime dtype (from db-dtypes package)
```

--------------------------------

### Run a Specific Sample Test for Google Cloud BigQuery Python Library

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Change directory to `samples/snippets` and use `nox` with the `-k` flag to execute a single, named sample test. This is useful for focused testing during development or debugging.

```bash
cd samples/snippets
nox -s py-3.9 -- -k <name of test>
```

--------------------------------

### Create a New BigQuery Dataset (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Explains how to provision a new BigQuery dataset within a project using the `create_dataset` method, specifying its properties.

```python
# [START bigquery_create_dataset]
# Code from ../samples/create_dataset.py
# [END bigquery_create_dataset]
```

--------------------------------

### List BigQuery Datasets for a Project (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Demonstrates how to list all BigQuery datasets associated with a Google Cloud project using the `list_datasets` method. This operation retrieves basic information about each dataset.

```python
# [START bigquery_list_datasets]
# Code from ../samples/list_datasets.py
# [END bigquery_list_datasets]
```

--------------------------------

### Google Cloud BigQuery Python Client Additional Documentation Topics

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/reference.rst

Links to supplementary documentation pages covering specific aspects of the `google.cloud.bigquery` library. These topics provide in-depth information on job details, query specifics, magic commands, enums, and various SQL types.

```APIDOC
Topic: job_base (Job Base)
Topic: query (Query Details)
Topic: format_options (External Configuration Format Options)
Topic: magics (Magics)
Topic: enums (Enums)
Topic: bigquery/standard_sql (Helper SQL Type Classes)
Topic: bigquery/legacy_proto_types (Legacy Proto-based Types - Deprecated)
```

--------------------------------

### Run Unit Tests with Nox

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Commands to execute all unit tests or a specific unit test for the `python-bigquery` library using the `nox` test automation tool. Unit tests are defined in `noxfile.py`.

```bash
nox -s unit
```

```bash
nox -s unit-3.13 -- -k <name of test>
```

--------------------------------

### google.cloud.bigquery.client.Client Constructor (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/client.rst

API documentation for the `google.cloud.bigquery.client.Client` constructor, detailing the `project` parameter used to explicitly set the Google Cloud project ID. This parameter allows overriding the project inferred from the execution environment.

```APIDOC
google.cloud.bigquery.client.Client:
  __init__(project: str = None, ...):
    project: (Optional) The Google Cloud project ID to associate with the client. If not provided, the library attempts to infer the project from the environment (e.g., explicit environment variables, Google App Engine, Google Compute Engine).
```

--------------------------------

### Run Code Linting with Nox

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Command to check for PEP8 compliance and other linting issues in the codebase using the `nox` session `lint`. Environment variables can be set to speed up the process.

```bash
nox -s lint
```

--------------------------------

### Run System Tests with Nox

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Commands to execute all system tests or a specific system test for the `python-bigquery` library using the `nox` test automation tool. System tests are configured for Python 3.9 and 3.13.

```bash
nox -s system
```

```bash
nox -s system-3.13 -- -k <name of test>
```

--------------------------------

### Retrieve a BigQuery Dataset Resource (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Illustrates how to fetch a specific BigQuery dataset resource to ensure the most up-to-date information, using the `get_dataset` method.

```python
# [START bigquery_get_dataset]
# Code from ../samples/get_dataset.py
# [END bigquery_get_dataset]
```

--------------------------------

### Run Test Coverage for Google Cloud BigQuery Python Library

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Execute the `nox` command to measure and report test statement coverage for the entire codebase. This ensures the project maintains 100% test coverage after each commit.

```bash
nox -s cover
```

--------------------------------

### BigQuery DB-API Module Reference

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/dbapi.rst

References the `google.cloud.bigquery.dbapi` module, indicating that all its members and inheritance hierarchy should be documented. This is a Sphinx automodule directive used for generating API documentation.

```APIDOC
google.cloud.bigquery.dbapi
  :members:
  :show-inheritance:
```

--------------------------------

### Configure OpenTelemetry Tracer Provider for Cloud Trace

Source: https://github.com/googleapis/python-bigquery/blob/main/README.rst

Python code demonstrating how to set up an OpenTelemetry TracerProvider with a BatchSpanProcessor and CloudTraceSpanExporter to publish tracing data to Google Cloud Trace. This enables monitoring of BigQuery API calls.

```python
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.cloud_trace import CloudTraceSpanExporter
tracer_provider = TracerProvider()
tracer_provider = BatchSpanProcessor(CloudTraceSpanExporter())
trace.set_tracer_provider(TracerProvider())
```

--------------------------------

### List BigQuery Datasets by Label (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Shows how to filter and list BigQuery datasets based on specific labels applied to them, utilizing the `list_datasets` method.

```python
# [START bigquery_list_datasets_by_label]
# Code from ../samples/list_datasets_by_label.py
# [END bigquery_list_datasets_by_label]
```

--------------------------------

### Google Cloud BigQuery Python Client Core Concepts

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/reference.rst

Overview of the foundational classes in the `google.cloud.bigquery` library, detailing their roles in managing BigQuery connections, datasets, and tables. These classes form the basis for interacting with the BigQuery API.

```APIDOC
Class: google.cloud.bigquery.client.Client
  Description: Manages connections to the BigQuery API.
  Usage: Use client methods to run jobs (e.g., QueryJob via Client.query) and manage resources.
Class: google.cloud.bigquery.dataset.Dataset
  Description: Represents a collection of tables.
Class: google.cloud.bigquery.table.Table
  Description: Represents a single "relation" within BigQuery.
```

--------------------------------

### Check for BigQuery Dataset Existence (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Demonstrates how to verify if a BigQuery dataset exists by attempting to retrieve it with the `get_dataset` method and handling potential errors.

```python
# [START bigquery_dataset_exists]
# Code from ../samples/dataset_exists.py
# [END bigquery_dataset_exists]
```

--------------------------------

### BigQuery DB-API Query Parameter Styles

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/dbapi.rst

Illustrates the two primary parameter styles supported by the BigQuery DB-API: `qmark` for unnamed/positional parameters and `pyformat` for named parameters, adhering to PEP 249 standards for database API specification.

```SQL
insert into people (name, income) values (?, ?)
```

```SQL
insert into people (name, income) values (%(name)s, %(income)s)
```

--------------------------------

### Configure OpenTelemetry Tracer for Cloud Trace

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/README.rst

Sets up the OpenTelemetry tracer provider in Python to export tracing data to Google Cloud Trace, enabling observability for BigQuery API calls.

```python
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.cloud_trace import CloudTraceSpanExporter
tracer_provider = TracerProvider()
tracer_provider = BatchSpanProcessor(CloudTraceSpanExporter())
trace.set_tracer_provider(TracerProvider())
```

--------------------------------

### Support `BIGQUERY_EMULATOR_HOST` Environment Variable

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Enables the use of the `BIGQUERY_EMULATOR_HOST` environment variable to configure the BigQuery client to connect to a local emulator instead of the production BigQuery service. This simplifies local development and testing.

```APIDOC
Environment Variable:
  BIGQUERY_EMULATOR_HOST: str
    Specifies the host and port of the BigQuery emulator (e.g., 'localhost:9000').
```

--------------------------------

### Format Code with Black using Nox

Source: https://github.com/googleapis/python-bigquery/blob/main/CONTRIBUTING.rst

Command to automatically format Python code using the `black` formatter via the `nox` session `blacken`, ensuring adherence to the project's coding style.

```bash
nox -s blacken
```

--------------------------------

### Introduce google.cloud.bigquery.dbapi package

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

A new package, `google.cloud.bigquery.dbapi`, has been added. This package provides an implementation of the PEP-249 DB-API specification for standardized database interaction.

```APIDOC
Package: google.cloud.bigquery.dbapi (PEP-249 DB-API)
```

--------------------------------

### Initialize BigQuery Client with Explicit Project ID (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/client.rst

Demonstrates how to create a `bigquery.Client` instance in Python, explicitly specifying the Google Cloud project ID. This method overrides any project inferred from the environment, ensuring the client operates within the specified project for billing and access control.

```python
from google.cloud import bigquery
client = bigquery.Client(project='PROJECT_ID')
```

--------------------------------

### BigQuery Client Dependency Updates

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Details the update to `google-cloud-core` and the relocation of `google-api-core`.

```APIDOC
Dependencies:
- Updating to `google-cloud-core ~= 0.28`
- `google-api-core` package moved out of `google-cloud-core`. (#4221)
```

--------------------------------

### Retrieve BigQuery Dataset Labels (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Explains how to fetch and inspect the labels associated with a BigQuery dataset using the `get_dataset` method.

```python
# [START bigquery_get_dataset_labels]
# Code from ../samples/get_dataset_labels.py
# [END bigquery_get_dataset_labels]
```

--------------------------------

### Load BigQuery IPython Magics Extension

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/magics.rst

Registers the BigQuery IPython magics extension within a Jupyter notebook session, enabling the use of `%%bigquery` and other related magic commands for direct SQL execution.

```Python
%load_ext bigquery_magics
```

--------------------------------

### BigQuery Dataset Class Method Relocation

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Methods previously on the `Dataset` class have been moved to the `client` object, and attribute names and constructor parameters have been updated.

```APIDOC
Dataset Class Changes:
- `client` removed from `Dataset` class. (#4018)
- `dataset.exists()` removed. (#3996)
- `dataset.list_tables()` moved to `client.list_dataset_tables()`. (#4013)
- `dataset.delete()` moved to `client.delete_dataset()`. (#4012)
- `dataset.patch()` and `dataset.update()` moved to `client.update_dataset()`. (#4003)
- `dataset.create()` moved to `client.create_dataset()`. (#3982)
- `dataset.reload()` moved to `client.get_dataset()`. (#3973)
- `Dataset.name` attribute renamed to `Dataset.dataset_id`. (#3955)
- `client.dataset()` now returns a `DatasetReference` instead of `Dataset`. (#3944)
- Class renamed: `dataset.AccessGrant` to `dataset.AccessEntry`. (#3798)
- `dataset.table()` now returns a `TableReference` instead of a `Table`. (#4014)
- `Dataset` constructor now takes a `DatasetReference`. (#4036)
```

--------------------------------

### JavaScript Client-Side Page Redirection

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/generated/google.cloud.bigquery.magics.html

This snippet demonstrates a basic client-side redirection using JavaScript. It assigns a new URL to `window.location.href`, causing the browser to navigate to the specified relative path. This is commonly used for simple page navigation or redirects within a web application.

```JavaScript
window.location.href = "../magics.html"
```

--------------------------------

### Google Cloud BigQuery Python Client API Module References

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/reference.rst

References to key modules within the `google.cloud.bigquery` library, providing access to various BigQuery functionalities and resource types. Each module encapsulates specific aspects of the BigQuery API.

```APIDOC
Module: google.cloud.bigquery.client
Module: google.cloud.bigquery.job
Module: google.cloud.bigquery.dataset
Module: google.cloud.bigquery.table
Module: google.cloud.bigquery.model
Module: google.cloud.bigquery.routine
Module: google.cloud.bigquery.schema
Module: google.cloud.bigquery.retry
Module: google.cloud.bigquery.external_config
Module: google.cloud.bigquery.encryption_configuration
```

--------------------------------

### Add Labels to a BigQuery Dataset (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Demonstrates how to apply custom labels to a BigQuery dataset for organization and filtering purposes, using the `update_dataset` method.

```python
# [START bigquery_label_dataset]
# Code from ../samples/label_dataset.py
# [END bigquery_label_dataset]
```

--------------------------------

### Support for BigQuery Table Snapshots (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The BigQuery Python client library now supports BigQuery table snapshots, enabling users to create and manage point-in-time copies of tables.

```APIDOC
Feature: Table Snapshots
  Description: API support for creating and managing BigQuery table snapshots.
```

--------------------------------

### Python Project Dependency List

Source: https://github.com/googleapis/python-bigquery/blob/main/samples/geography/requirements-test.txt

This snippet specifies the exact versions of Python packages required for the project's development and testing environment. It includes common testing frameworks like pytest and mock.

```Python
pytest==8.4.1
mock==5.2.0
pytest-xdist==3.7.0
```

--------------------------------

### Copy BigQuery Table

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Illustrates how to copy an entire BigQuery table, including its data and schema, to a new destination table using the `copy_table` method. This is useful for creating backups or duplicating datasets.

```python
Code from file: `../samples/copy_table.py` between `[START bigquery_copy_table]` and `[END bigquery_copy_table]`.
```

--------------------------------

### Pinning grpcio Dependency Version

Source: https://github.com/googleapis/python-bigquery/blob/main/testing/constraints-3.10.txt

This snippet specifies the exact version of the `grpcio` library required for the project. Pinning dependencies helps prevent unexpected breaking changes from newer versions and ensures reproducible builds across different environments. `grpcio` is a Python library that provides gRPC functionality, often used for high-performance inter-service communication.

```Python
grpcio==1.47.0
```

--------------------------------

### BigQuery Table Class Method Relocation

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Methods previously on the `Table` class have been moved to the `client` object, streamlining the API and centralizing operations.

```APIDOC
Table Class Changes:
- `client` removed from `Table` class. (#4159)
- `table.exists()` removed. (#4145)
- `table.list_parations` moved to `client.list_partitions`. (#4146)
- `table.upload_from_file` moved to `client.load_table_from_file`. (#4136)
- `table.update()` and `table.patch()` moved to `client.update_table()`. (#4076)
- `table.insert_data()` moved to `client.create_rows()`. Automatically generates row IDs if not supplied. (#4151, #4173)
- `table.fetch_data()` moved to `client.list_rows()`. (#4119, #4143)
- `table.delete()` moved to `client.delete_table()`. (#4066)
- `table.create()` moved to `client.create_table()`. (#4038, #4043)
- `table.reload()` moved to `client.get_table()`. (#4004)
- `Table.name` attribute renamed to `Table.table_id`. (#3959)
- `Table` constructor now takes a `TableReference` as parameter. (#3997)
```

--------------------------------

### Add nullMarker support for BigQuery Load Jobs

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Introduces support for specifying a `nullMarker` in BigQuery Load Jobs. This allows users to define a custom string that should be interpreted as a NULL value during data loading.

```APIDOC
LoadJobConfig:
  nullMarker: str
```

--------------------------------

### Add google.cloud.bigquery.dbapi Package (Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Introduces the `google.cloud.bigquery.dbapi` package. This new package provides an implementation of the PEP-249 DB-API specification, enabling BigQuery to be used with standard Python database interfaces.

```APIDOC
Package:
  google.cloud.bigquery.dbapi
```

--------------------------------

### Update BigQuery Dataset Metadata (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Shows how to modify properties of an existing BigQuery dataset, such as its description, using the `update_dataset` method.

```python
# [START bigquery_update_dataset_description]
# Code from ../samples/update_dataset_description.py
# [END bigquery_update_dataset_description]
```

--------------------------------

### Add Table.row_from_mapping Helper (Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Introduces a new helper method `row_from_mapping` to the `Table` class, facilitating row creation from mapping objects. This simplifies the process of converting dictionary-like data into BigQuery table rows.

```APIDOC
Table:
  row_from_mapping(mapping: dict) -> Row
```

--------------------------------

### Google Cloud BigQuery Python Project Dependency Constraints

Source: https://github.com/googleapis/python-bigquery/blob/main/testing/constraints-3.9.txt

This file, typically named `constraints.txt`, pins specific versions of Python packages required by the Google Cloud BigQuery client library. Its primary purpose is to ensure consistent dependency resolution and compatibility during test sessions, especially for newer Python versions. The file is intended for semi-automatic maintenance.

```requirements.txt
# This constraints file is used to make sure that the latest dependency versions
# we claim to support in setup.py are indeed installed in test sessions in the most
# recent Python version supported (3.9 at the time of writing - 2021-05-05).
#
# NOTE: Not comprehensive yet, will eventually be maintained semi-automatically by
# the renovate bot.
bigquery-magics==0.6.0
db-dtypes==1.0.4
geopandas==0.9.0
google-api-core==2.11.1
google-auth==2.14.1
google-cloud-bigquery-storage==2.18.0
google-cloud-core==2.4.1
google-resumable-media==2.0.0
grpcio==1.47.0
grpcio==1.49.1; python_version >= '3.11'
ipywidgets==7.7.1
ipython==7.23.1
ipykernel==6.2.0
opentelemetry-api==1.1.0
opentelemetry-instrumentation==0.20b0
opentelemetry-sdk==1.1.0
numpy==1.20.2
packaging==24.2.0
pandas==1.3.0
pandas-gbq==0.26.1
proto-plus==1.22.3
protobuf==3.20.2
pyarrow==4.0.0
python-dateutil==2.8.2
requests==2.21.0
Shapely==1.8.4
matplotlib==3.7.1
```

--------------------------------

### Add view_use_legacy_sql property to Table

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

A new property, `view_use_legacy_sql`, has been added to the `Table` class. This property enables the creation of views using either legacy or standard SQL syntax.

```APIDOC
Table:
  view_use_legacy_sql: bool
```

--------------------------------

### Load ORC Data from Cloud Storage to BigQuery

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Demonstrates how to load data from an ORC file stored in Google Cloud Storage into a BigQuery table. This method uses a URI to specify the source file.

```python
Code from file: `../samples/load_table_uri_orc.py` between `[START bigquery_load_table_gcs_orc]` and `[END bigquery_load_table_gcs_orc]`.
```

--------------------------------

### Support Script Options in Query Job Configuration (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The BigQuery Python client library now allows specifying script options within the query job configuration, providing more control over script execution.

```APIDOC
Class: QueryJobConfig
  Property: script_options
  Description: Added support for configuring script-specific options within a query job.
```

--------------------------------

### BigQuery Client Interface Additions

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Introduces new features and interface elements, such as support for external table configurations, a new `Row` class for flexible data access, options for job ID generation, and various new properties and client methods.

```APIDOC
Interface Additions:
- External table configuration support:
  - In query jobs (#4191)
  - In tables (#4193)
- New `Row` class:
  - Access by integer index (like tuple)
  - Access by string index (like dictionary)
  - Access by attribute (like object) (#4149)
- `client.create_rows_json()`: Bypass conversions on streaming writes. (#4189)
- `client.get_job()`: Get arbitrary jobs. (#3804, #4213)
- `client.list_datasets()`: Add filter option. (#4205)
- `Dataset` class: Add support for labels. (#4026)
- `DatasetReference` class: New class. (#3938, #3942, #3993)
- `ExtractJob.destination_uri_file_counts` property. (#3803)
- `QueryJob` properties:
  - `undeclared_query_parameters` (#3802)
  - `referenced_tables` (#3801)
  - Scalar statistics properties (#3800)
  - `query_plan` (#3799)
- `Table` class: Add support for labels. (#4207)
- `Table.streaming_buffer` property. (#4161)
- `TableReference` class: New class. (#3942)
- Update dataset access entries support. (#4197)
- Atomic read-modify-write of a dataset using etag support. (#4052)
- Job ID generation with user-supplied prefix option. (#4198)
```

--------------------------------

### Load CSV Data with Auto-Schema Detection from Cloud Storage to BigQuery

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Illustrates loading data from a CSV file in Google Cloud Storage into BigQuery, automatically detecting the schema. This simplifies the loading process by inferring column types.

```python
Code from file: `../samples/load_table_uri_autodetect_csv.py` between `[START bigquery_load_table_gcs_csv_autodetect]` and `[END bigquery_load_table_gcs_csv_autodetect]`.
```

--------------------------------

### Add Support for BigQuery Table Clones

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Introduces new functionality to support BigQuery table cloning operations within the client library. This likely involves new methods or parameters for creating table clones.

```APIDOC
Method: google.cloud.bigquery.Client.create_table_clone(
  source_table: Union[str, Table],
  destination_table: Union[str, Table],
  ...
)
```

--------------------------------

### Google Cloud BigQuery Python Client: New API Features and Classes

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Details new classes, properties, and methods added to the BigQuery Python client library, enhancing functionality for tables, datasets, and jobs. This includes new reference classes, client-level methods, and specific property additions to existing objects.

```APIDOC
# New Classes and Behaviors
class Row:
  # Allows access by integer index (tuple-like), string index (dict-like), or attribute access (object-like).

class TableReference:
  # New class for referencing tables.

class DatasetReference:
  # New class for referencing datasets.

class LoadJobConfig:
  # New configuration class for LoadJob.

class CopyJobConfig:
  # New configuration class for CopyJob.

# Client Methods
client.create_rows_json(rows: list) -> None
  # Bypasses conversions for streaming writes.

client.get_job(job_id: str) -> Job
  # Retrieves arbitrary jobs by ID.

client.list_datasets(filter: dict = None) -> list[Dataset]
  # Adds an optional filter parameter for listing datasets.

# Table API Additions
Table.streaming_buffer: StreamingBuffer
  # New property for streaming buffer information.

Table.labels: dict
  # Support for adding labels to tables.

# Dataset API Additions
Dataset.labels: dict
  # Support for adding labels to datasets.

Dataset.update_access_entries(entries: list) -> None
  # Supports updating dataset access entries.

Dataset.atomic_read_modify_write(etag: str) -> None
  # Supports atomic read-modify-write operations using an etag.

# Job API Additions
ExtractJob.destination_uri_file_counts: int
  # New property for file counts in destination URIs.

QueryJob.undeclared_query_parameters: list
  # New property for undeclared query parameters.

QueryJob.referenced_tables: list[TableReference]
  # New property for tables referenced by the query.

QueryJob.scalar_statistics: dict
  # New properties for scalar statistics.

QueryJob.query_plan: dict
  # New property for the query execution plan.

# Other Additions
Job ID Generation:
  # Option to generate job IDs with a user-supplied prefix.
```

--------------------------------

### Add page_size Parameter to List Methods (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `list_tables`, `list_projects`, `list_datasets`, `list_models`, `list_routines`, and `list_jobs` methods now accept a `page_size` parameter. This allows users to control the number of items returned per page when listing resources.

```APIDOC
Methods: list_tables(), list_projects(), list_datasets(), list_models(), list_routines(), list_jobs()
  Parameters:
    page_size (int, optional): The maximum number of results to return per page. Controls pagination.
```

--------------------------------

### Overwrite BigQuery Table with Avro Data from Cloud Storage

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Shows how to replace all existing data in a BigQuery table with data from an Avro file located in Google Cloud Storage. This operation effectively truncates the table and then loads new data.

```python
Code from file: `../samples/load_table_uri_truncate_avro.py` between `[START bigquery_load_table_gcs_avro_truncate]` and `[END bigquery_load_table_gcs_avro_truncate]`.
```

--------------------------------

### BigQuery DB-API Explicit Type for Named Parameters

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/dbapi.rst

Demonstrates how to provide explicit type information for named parameters in BigQuery SQL queries using an extended parameter syntax (e.g., `%(name:string)s`). This is crucial when automatic type inference fails or is incorrect, ensuring data integrity.

```SQL
insert into people (name, income) values (%(name:string)s, %(income:numeric)s)
```

--------------------------------

### BigQuery DB-API Passing Struct Data Type

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/dbapi.rst

Illustrates the *only* method to pass `struct` data types to BigQuery using the DB-API. This involves explicitly defining the struct's schema within the parameter placeholder (e.g., `%(:struct<x float64, y float64>)s`) and providing a corresponding Python dictionary as the parameter value.

```Python
cursor.execute(
    "insert into points (point) values (%(:struct<x float64, y float64>)s)",
    [{"x": 10, "y": 20}],
    )
```

--------------------------------

### Implement Python Futures interface for Jobs

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Jobs now implement the Python Futures interface. This allows users to call `job.result()` to asynchronously wait for job completion, replacing manual polling mechanisms.

```APIDOC
Job:
  result() -> Any
```

--------------------------------

### Fix __eq__ and __ne__ methods

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Corrected the implementation of `__eq__` (equality) and `__ne__` (inequality) methods. This ensures accurate object comparison for various classes within the library.

```APIDOC
Object: __eq__, __ne__ (Fixes)
```

--------------------------------

### Add autodetect Property to LoadTableFromStorageJob (Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Introduces an `autodetect` property on `LoadTableFromStorageJob`. This property allows for automatic schema detection when loading tables from storage, simplifying the load process by inferring schema from the data.

```APIDOC
LoadTableFromStorageJob:
  autodetect: bool
```

--------------------------------

### BigQuery Job Class Updates and Renames

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Updates to job-related classes, including making `job.begin()` private, introducing new configuration classes, and renaming various job methods and attributes.

```APIDOC
Job Class Changes:
- `job.begin()` method made private. (#4242)
- `LoadJobConfig` class added and `LoadJob` modified. (#4103, #4137)
- `CopyJobConfig` class added and `CopyJob` modified. (#4051, #4059)
- Type of Job's and Query's `default_dataset` changed from `Dataset` to `DatasetReference`. (#4037)
- `client.load_table_from_storage()` renamed to `client.load_table_from_uri()`. (#4235)
- `client.extract_table_to_storage` renamed to `client.extract_table()`. Method starts the extract job immediately. (#3991, #4177)
- `XJob.name` renamed to `XJob.job_id`. (#3962)
- Job class renames:
  - `LoadTableFromStorageJob` to `LoadJob`
  - `ExtractTableToStorageJob` to `jobs.ExtractJob` (#3797)
```

--------------------------------

### BigQuery Client Bug Fixes

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Addresses various bug fixes in the BigQuery client library, including correct timeout parameter population, automatic retries for idempotent RPCs, and improved parsing of timestamps and array parameters.

```APIDOC
Fixes:
- Populate timeout parameter correctly for queries (#4209)
- Automatically retry idempotent RPCs (#4148, #4178)
- Parse timestamps in query parameters using canonical format (#3945)
- Parse array parameters that contain a struct type. (#4040)
- Support Sub Second Datetimes in row data (#3901, #3915, #3926)
```

--------------------------------

### Add support for custom null marker

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

General support for defining a custom null marker has been added across relevant BigQuery operations. This enhances flexibility for handling NULL values in various contexts.

```APIDOC
Client: (Custom null marker support)
```

--------------------------------

### Add autodetect property to LoadTableFromStorageJob

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Introduces an `autodetect` property on the `LoadTableFromStorageJob` class. Setting this property to `True` enables automatic schema detection during table loading from storage.

```APIDOC
LoadTableFromStorageJob:
  autodetect: bool
```

--------------------------------

### Refactor: Move google.cloud.future

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `google.cloud.future` module has been relocated to `google.api.core`. This is an internal refactoring to consolidate core API utilities.

```APIDOC
Module: google.cloud.future -> google.api.core
```

--------------------------------

### Load JSON Data with Auto-Schema Detection from Cloud Storage to BigQuery

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Shows how to load data from a JSON file in Google Cloud Storage into BigQuery, with automatic schema detection. This is useful for semi-structured data where the schema might not be explicitly defined beforehand.

```python
Code from file: `../samples/load_table_uri_autodetect_json.py` between `[START bigquery_load_table_gcs_json_autodetect]` and `[END bigquery_load_table_gcs_json_autodetect]`.
```

--------------------------------

### Allow multi-page fetching with max_results

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

When `max_results` is set, it is now possible to fetch results beyond the first page. This enhancement enables more flexible and efficient pagination for large query results.

```APIDOC
QueryResults: (Multi-page fetching with max_results)
```

--------------------------------

### Support for Decimal Target Types (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The BigQuery Python client library now includes support for decimal target types, allowing for more precise handling of decimal values in data operations.

```APIDOC
Data Type: Decimal
  Description: Support for specifying decimal types as target types in BigQuery operations.
```

--------------------------------

### Python BigQuery Enums Module API Reference

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/enums.rst

Documents the `google.cloud.bigquery.enums` module, which provides a collection of enumerations and constants essential for interacting with the Google Cloud BigQuery API in Python. This reference includes all public and undocumented members of the module.

```APIDOC
Module: google.cloud.bigquery.enums
  Description: Provides enumerations and constants for Google Cloud BigQuery operations in Python.
  Members Included: All public and undocumented members of the module.
  Typical Contents:
    - Enums (e.g., QueryPriority, JobState, StandardSqlDataType)
    - Constants (e.g., DEFAULT_RETRY)
```

--------------------------------

### Add Support for Parquet Options (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The BigQuery Python client library now includes support for specifying Parquet options, enabling more granular control when working with Parquet formatted data.

```APIDOC
File Format: Parquet
  Configuration: Parquet Options
  Description: API support for configuring specific options when interacting with Parquet data.
```

--------------------------------

### BigQuery REST API Methods for Query Operations and Retries

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/design/query-retries.md

Details the behavior of key BigQuery REST API methods (`jobs.insert`, `jobs.query`, `jobs.getQueryResults`) as they relate to query initiation, idempotency, and error handling within the Python client library's retry mechanism.

```APIDOC
BigQuery Query API Design Principles:
  - Safe Retries: Prevent duplicate query execution.
  - Idempotency: Achieved via job IDs or request IDs.

Python Client Library Retry Mechanism:
  - Configurable via google-api-core.retry.Retry object.
  - Re-issues queries only for retryable failures.

BigQuery REST API Methods:

1. jobs.insert:
   - Purpose: Starts a query job.
   - REST Endpoint: https://cloud.google.com/bigquery/docs/reference/rest/v2/jobs/insert
   - Idempotency: Achieved by populating 'jobReference.jobId'.
     - If a request with the same 'jobId' is received, the API fails (job already exists).
   - Python Client Usage: Default method for starting queries.

2. jobs.query:
   - Purpose: Starts a query job (alternative to jobs.insert).
   - REST Endpoint: https://cloud.google.com/bigquery/docs/reference/rest/v2/jobs/query
   - Idempotency: Achieved via 'requestId' parameter.
     - 'requestId' provides a window of idempotency for duplicate requests.
   - Key Difference from jobs.insert: Does not accept a job ID directly.
   - Python Client Usage: Supported via 'api_method' parameter (v3.0+).

3. jobs.getQueryResults:
   - Purpose: Waits for a query to finish and fetches results.
   - REST Endpoint: https://cloud.google.com/bigquery/docs/reference/rest/v2/jobs/getQueryResults
   - Error Behavior: Translates query job failures into HTTP error status codes.
   - Error Inspection: Client library inspects the error response body to disambiguate.
     - If error corresponds to query job failure, 'errors' array field is populated.
     - First element in 'errors' array indicates the direct cause of failure.
     - Only specific error messages (e.g., "backendError", "rateLimitExceeded") indicate retryable failures.
     - Non-retryable errors (e.g., invalid query syntax) do not trigger re-issue.
```

--------------------------------

### Support Passing Struct Data to DB API (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The BigQuery Python client library now supports passing struct data types to the DB API, enhancing compatibility and data handling capabilities.

```APIDOC
Data Type: Struct
  Integration: DB API
  Description: Ability to pass structured data (structs) directly to the BigQuery DB API.
```

--------------------------------

### Restore Deleted BigQuery Table from Snapshot

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Illustrates how to restore a previously deleted BigQuery table by copying it from a snapshot using the `copy_table` method. BigQuery retains table snapshots for a limited time, allowing for recovery.

```python
Code from file: `../samples/undelete_table.py` between `[START bigquery_undelete_table]` and `[END bigquery_undelete_table]`.
```

--------------------------------

### Add job_name Argument to Table.upload_from_file (Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

The `Table.upload_from_file` method now accepts a `job_name` argument. This enhancement allows developers to explicitly specify the job ID for the upload operation, providing better control and traceability.

```APIDOC
Table:
  upload_from_file(source, destination, ..., job_name: str = None, ...)
```

--------------------------------

### Refactor: Move google.cloud.iterator

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `google.cloud.iterator` module has been relocated to `google.api.core.page_iterator`. This internal refactoring centralizes pagination utilities.

```APIDOC
Module: google.cloud.iterator -> google.api.core.page_iterator
```

--------------------------------

### Enable Unsetting Policy Tags on Schema Fields (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The BigQuery Python client library now allows users to unset policy tags on schema fields, providing more flexibility in managing data governance policies.

```APIDOC
Schema Field Property: Policy Tags
  Action: Unsetting
  Description: API support for unsetting existing policy tags on BigQuery table schema fields.
```

--------------------------------

### Implement Python Futures Interface for BigQuery Jobs (Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

BigQuery Job objects now implement the Python Futures interface. This allows users to call `job.result()` to wait for jobs to complete asynchronously, eliminating the need for manual polling of job status and simplifying asynchronous operations.

```APIDOC
Job:
  result() -> Any
```

--------------------------------

### Add job_name argument to Table.upload_from_file

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `Table.upload_from_file` method now accepts a `job_name` argument. This optional argument allows explicit specification of the job ID for the upload operation.

```APIDOC
Table:
  upload_from_file(..., job_name: str = None)
```

--------------------------------

### Add `__str__` Method to BigQuery Table Object

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Adds a `__str__` method to the `Table` class, allowing for a more user-friendly string representation of BigQuery table objects when printed or converted to string.

```APIDOC
class google.cloud.bigquery.Table:
  def __str__(self) -> str:
    """Returns a string representation of the table."""
```

--------------------------------

### Support Parameterized NUMERIC, BIGNUMERIC, STRING, BYTES Types (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The BigQuery Python client library now supports parameterized `NUMERIC`, `BIGNUMERIC`, `STRING`, and `BYTES` types, allowing for more flexible and precise type definitions.

```APIDOC
Data Types: NUMERIC, BIGNUMERIC, STRING, BYTES
  Feature: Parameterization
  Description: Support for parameterized versions of these data types, allowing for specification of precision, scale, length, etc.
```

--------------------------------

### Overwrite BigQuery Table with ORC Data from Cloud Storage

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Shows how to replace all existing data in a BigQuery table with data from an ORC file located in Google Cloud Storage. This provides a way to completely refresh table contents from an ORC source.

```python
Code from file: `../samples/load_table_uri_truncate_orc.py` between `[START bigquery_load_table_gcs_orc_truncate]` and `[END bigquery_load_table_gcs_orc_truncate]`.
```

--------------------------------

### Breaking Change: `create_job` No Longer Removes Destination Tables

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `create_job` method no longer automatically removes destination tables. Users must explicitly manage destination table creation or deletion if required, changing previous default behavior.

```APIDOC
Method: google.cloud.bigquery.Client.create_job(job)
  Behavior Change:
    Destination tables are no longer automatically removed by this method.
```

--------------------------------

### BigQuery DB-API Explicit Type for Unnamed Parameters

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/dbapi.rst

Shows how to provide explicit type information for unnamed/positional parameters in BigQuery SQL queries. This is achieved by using a modified named syntax without a name (e.g., `%(:string)s`), allowing precise type specification for positional arguments.

```SQL
insert into people (name, income) values (%(:string)s, %(:numeric)s)
```

--------------------------------

### Add Table.row_from_mapping helper

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Adds a helper method `row_from_mapping` to the `Table` class. This method facilitates creating `Row` objects directly from a mapping (e.g., a dictionary).

```APIDOC
Table:
  row_from_mapping(mapping: dict) -> Row
```

--------------------------------

### Google Cloud BigQuery Python Client: Breaking API Changes and Removals

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Documents significant breaking changes, method removals, renames, and class restructuring in the BigQuery Python client library. This impacts client-level methods, and the APIs for Table, Dataset, and Job objects, requiring updates to existing codebases.

```APIDOC
# General Client Method Changes
client.run_async_query() -> REMOVED
  # Use client.query() instead.

client.run_sync_query() -> REMOVED
  # Use client.query_rows() instead.

get_query_results() -> PRIVATE
  # Now private. QueryJob.result() returns rows directly.

client.load_table_from_storage() -> RENAMED
  # Renamed to client.load_table_from_uri().

client.extract_table_to_storage() -> RENAMED
  # Renamed to client.extract_table(). Method starts job immediately.

# Query Results
QueryResults -> READ-ONLY
  # QueryResults objects are now read-only.

# Module Changes
*QueryParameter, UDFResource -> MOVED
  # Moved to 'query' module (still exposed in 'bigquery' module).

# Table API Changes
Table.client -> REMOVED
  # Client object removed from Table instances.

Table.exists() -> REMOVED

Table.list_parations() -> MOVED
  # Moved to client.list_partitions().

Table.upload_from_file() -> MOVED
  # Moved to client.load_table_from_file().

Table.update() -> MOVED
  # Moved to client.update_table().

Table.patch() -> MOVED
  # Moved to client.update_table().

Table.insert_data() -> MOVED
  # Moved to client.create_rows(). Automatically generates row IDs if not supplied.

Table.fetch_data() -> MOVED
  # Moved to client.list_rows().

Table.delete() -> MOVED
  # Moved to client.delete_table().

Table.create() -> MOVED
  # Moved to client.create_table().

Table.reload() -> MOVED
  # Moved to client.get_table().

Table.name -> RENAMED
  # Renamed to Table.table_id.

Table constructor:
  # Now takes a TableReference as parameter.

# Dataset API Changes
Dataset.client -> REMOVED
  # Client object removed from Dataset instances.

Dataset.exists() -> REMOVED

Dataset.list_tables() -> MOVED
  # Moved to client.list_dataset_tables().

Dataset.delete() -> MOVED
  # Moved to client.delete_dataset().

Dataset.patch() -> MOVED
  # Moved to client.update_dataset().

Dataset.update() -> MOVED
  # Moved to client.update_dataset().

Dataset.create() -> MOVED
  # Moved to client.create_dataset().

Dataset.reload() -> MOVED
  # Moved to client.get_dataset().

Dataset.name -> RENAMED
  # Renamed to Dataset.dataset_id.

client.dataset() -> RETURNS DatasetReference
  # Now returns a DatasetReference instead of a Dataset.

dataset.AccessGrant -> RENAMED
  # Renamed to dataset.AccessEntry.

dataset.table() -> RETURNS TableReference
  # Now returns a TableReference instead of a Table.

Dataset constructor:
  # Now takes a DatasetReference as parameter.

# Job API Changes
job.begin() -> PRIVATE
  # Method is now private.

Job.default_dataset, Query.default_dataset -> TYPE CHANGE
  # Type changed from Dataset to DatasetReference.

XJob.name -> RENAMED
  # Renamed to XJob.job_id for all job classes.

LoadTableFromStorageJob -> RENAMED
  # Renamed to LoadJob.

ExtractTableToStorageJob -> RENAMED
  # Renamed to jobs.ExtractJob.
```

--------------------------------

### Add Table.view_use_legacy_sql Property (Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Adds a `view_use_legacy_sql` property to the `Table` class. This property can be used to control whether a view is created using legacy SQL or standard SQL, offering flexibility in view definition.

```APIDOC
Table:
  view_use_legacy_sql: bool
```

--------------------------------

### Add get_query_results method to client

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

A new `get_query_results` method has been added to the client. This method allows direct retrieval of query results for a given job ID.

```APIDOC
Client:
  get_query_results(job_id: str, ...) -> QueryResults
```

--------------------------------

### Breaking Change: Removed Out-of-Date BigQuery ML Protocol Buffers

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Out-of-date BigQuery ML protocol buffers have been removed from the client library. This may affect users who were relying on these specific protobuf definitions for BigQuery ML interactions.

```APIDOC
Removed Components:
  Out-of-date BigQuery ML protocol buffer definitions.
```

--------------------------------

### Fix Inserting Non-Finite Floats with insert_rows() (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

A bug has been fixed in the `insert_rows()` method that previously caused issues when inserting non-finite floating-point values (e.g., NaN, Infinity).

```APIDOC
Method: insert_rows()
  Issue: Handling of non-finite floats (NaN, Inf)
  Resolution: Fixed to correctly handle and insert non-finite floating-point values.
```

--------------------------------

### Extract BigQuery Table Data to Cloud Storage

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Shows how to export data from a BigQuery table to Google Cloud Storage using the `extract_table` method. This is commonly used for data archival or for processing data with other tools.

```python
Code from file: `../snippets.py` between `[START bigquery_extract_table]` and `[END bigquery_extract_table]`.
```

--------------------------------

### Add Empty Column to BigQuery Table

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Demonstrates how to add a new, empty column to an existing BigQuery table using the `update_table` method. This operation modifies the table schema.

```python
Code from file: `../samples/add_empty_column.py` between `[START bigquery_add_empty_column]` and `[END bigquery_add_empty_column]`.
```

--------------------------------

### BigQuery Client Breaking Interface Changes

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Details significant changes to the client's public interface that may require code updates, including method removals, changes in return types, and module reorganizations.

```APIDOC
Breaking Interface Changes:
- `client.run_async_query()` removed; use `client.query()` instead. (#4130)
- `client.run_sync_query()` removed; use `client.query_rows()` instead. (#4065, #4248)
- `QueryResults` made read-only. (#4094, #4144)
- `get_query_results` made private. `QueryJob.result()` now returns rows. (#3883)
- `*QueryParameter` and `UDFResource` classes moved to `query` module (also exposed in `bigquery` module). (#4156)
```

--------------------------------

### Overwrite BigQuery Table with JSON Data from Cloud Storage

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Illustrates how to replace all existing data in a BigQuery table with data from a JSON file located in Google Cloud Storage. This is useful for updating tables with new JSON datasets.

```python
Code from file: `../samples/load_table_uri_truncate_json.py` between `[START bigquery_load_table_gcs_json_truncate]` and `[END bigquery_load_table_gcs_json_truncate]`.
```

--------------------------------

### Update BigQuery Table Metadata (Description)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Demonstrates how to update a property, such as the description, of an existing BigQuery table using the `update_table` method. This allows for modifying table metadata without affecting its data.

```python
Code from file: `../snippets.py` between `[START bigquery_update_table_description]` and `[END bigquery_update_table_description]`.
```

--------------------------------

### Overwrite BigQuery Table with CSV Data from Cloud Storage

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Demonstrates how to replace all existing data in a BigQuery table with data from a CSV file located in Google Cloud Storage. This is a common method for bulk updates or data refreshes.

```python
Code from file: `../samples/load_table_uri_truncate_csv.py` between `[START bigquery_load_table_gcs_csv_truncate]` and `[END bigquery_load_table_gcs_csv_truncate]`.
```

--------------------------------

### Add SchemaField Serialization and Deserialization (Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Enables the serialization and deserialization of `SchemaField` objects. This new capability allows for easier persistence, storage, and transfer of BigQuery table schema definitions.

```APIDOC
SchemaField:
  serialize()
  deserialize()
```

--------------------------------

### Delete BigQuery Table

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Demonstrates how to delete an existing BigQuery table using the `delete_table` method. This operation permanently removes the table and its data.

```python
Code from file: `../samples/delete_table.py` between `[START bigquery_delete_table]` and `[END bigquery_delete_table]`.
```

--------------------------------

### Add get_query_results Method to Client (Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Adds a `get_query_results` method directly to the BigQuery client. This provides a more streamlined and explicit way to retrieve the results of a BigQuery query.

```APIDOC
Client:
  get_query_results(job_id: str, project: str = None, ...) -> QueryResults
```

--------------------------------

### Insert Rows into BigQuery Table

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Illustrates how to insert new rows into an existing BigQuery table using the `insert_rows` method. This is suitable for streaming data into a table.

```python
Code from file: `../samples/table_insert_rows.py` between `[START bigquery_table_insert_rows]` and `[END bigquery_table_insert_rows]`.
```

--------------------------------

### Add SchemaField serialization/deserialization

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Added capabilities to serialize and deserialize `SchemaField` objects. This facilitates persistent storage and retrieval of schema definitions.

```APIDOC
SchemaField:
  (Serialization & Deserialization)
```

--------------------------------

### Delete Labels from a BigQuery Dataset (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Shows how to remove specific labels from a BigQuery dataset using the `update_dataset` method.

```python
# [START bigquery_delete_label_dataset]
# Code from ../samples/delete_dataset_labels.py
# [END bigquery_delete_label_dataset]
```

--------------------------------

### Poll for query completion via getQueryResults

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Query completion can now be polled using the `getQueryResults` method. This improves asynchronous query handling by providing a mechanism to check job status.

```APIDOC
Client:
  getQueryResults(job_id: str, ...) (for polling)
```

--------------------------------

### Remove QueryJob.results() Method (Breaking Change, Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

The `results()` method has been removed from the `QueryJob` class as a breaking change. Users should now migrate to using the `query_results()` method for retrieving query results.

```APIDOC
QueryJob:
  results() -> DEPRECATED
  query_results() -> QueryResults
```

--------------------------------

### Modify BigQuery Dataset Access Permissions (Python)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/datasets.rst

Illustrates how to update the Access Control List (ACL) for a BigQuery dataset, granting or revoking user permissions, via the `update_dataset` method.

```python
# [START bigquery_update_dataset_access]
# Code from ../samples/update_dataset_access.py
# [END bigquery_update_dataset_access]
```

--------------------------------

### Update QueryJob Methods with max_results Parameter (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `QueryJob` class methods in the BigQuery Python client library now support a `max_results` parameter. This parameter allows users to control the maximum number of results returned by certain `QueryJob` operations.

```APIDOC
Class: QueryJob
  Methods:
    - Any method that returns results:
      Parameters:
        max_results (int, optional): The maximum number of results to return. If unspecified, all results are returned.
```

--------------------------------

### Remove results() method from QueryJob

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `results()` method has been removed from the `QueryJob` class. Users should now use the `query_results()` method for fetching query results, which offers similar functionality.

```APIDOC
QueryJob:
  - results() (REMOVED)
  + query_results()
```

--------------------------------

### Breaking Change: `to_dataframe` Auto-Converts Dates, Removes `date_as_object`

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `to_dataframe` method now automatically converts out-of-bounds dates. Consequently, the `date_as_object` argument has been removed, simplifying date handling but requiring users to adapt to the new default conversion behavior.

```APIDOC
Method: google.cloud.bigquery.QueryJob.to_dataframe()
  Behavior Change:
    Out-of-bounds dates are now automatically converted.
  Argument Removal:
    `date_as_object` parameter has been removed.
```

--------------------------------

### Breaking Change: `to_dataframe` Uses `db-dtypes` for DATE/TIME Columns

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `to_dataframe` method now utilizes `dbdate` and `dbtime` dtypes from the `db-dtypes` package for BigQuery `DATE` and `TIME` columns. This provides more accurate and consistent type handling for these data types.

```APIDOC
Method: google.cloud.bigquery.QueryJob.to_dataframe()
  Returns:
    pandas.DataFrame: Columns with DATE data now use `db_dtypes.DateDtype`.
    pandas.DataFrame: Columns with TIME data now use `db_dtypes.TimeDtype`.
```

--------------------------------

### Breaking Change: Default DATETIME for Timezone-Naive Pandas Datetimes

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

When loading timezone-naive datetimes from Pandas DataFrames, the client library now defaults to the BigQuery `DATETIME` type. This ensures consistent handling of datetime values without timezone information.

```APIDOC
Loading Data:
  When loading timezone-naive pandas.Timestamp objects into BigQuery,
  they will now default to the BigQuery `DATETIME` type.
```

--------------------------------

### Disable Best-Effort Deduplication for Streaming Inserts (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The BigQuery Python client library has improved the ability to disable best-effort deduplication when performing streaming inserts, offering finer control over data ingestion.

```APIDOC
Method: Streaming Inserts
  Configuration: Deduplication
  Parameter: disable_best_effort_deduplication (bool, optional)
  Description: Enhanced control to disable best-effort deduplication for streaming inserts.
```

--------------------------------

### Allow explicit job_id in DB-API

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The DB-API implementation now permits explicit specification of the `job_id` for operations. This provides greater control over job identification and management.

```APIDOC
DB-API: (job_id can be explicitly specified)
```

--------------------------------

### Fix executemany Rowcount Reflection (APIDOC)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

A bug has been fixed where the `rowcount` property for `executemany` operations only reflected the last execution, rather than the cumulative count of all executions.

```APIDOC
Method: executemany()
  Property: rowcount
  Issue: Incorrectly reflected only the last execution's rowcount.
  Resolution: Fixed to correctly reflect the cumulative rowcount for all executions.
```

--------------------------------

### SchemaField becomes immutable and hashable

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `SchemaField` class is now immutable, meaning its state cannot be changed after creation. It is also hashable, allowing instances to be used in sets and as dictionary keys for improved data structure usage.

```APIDOC
SchemaField:
  (Immutable & Hashable)
```

--------------------------------

### SchemaField Becomes Immutable and Hashable (Breaking Change, Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

The `SchemaField` class is now immutable, meaning its state cannot be changed after creation. Additionally, it is now hashable, allowing `SchemaField` objects to be used as elements in sets or as keys in dictionaries, which was not possible before.

```APIDOC
SchemaField:
  (immutable)
  (hashable)
```

--------------------------------

### Insert Rows into BigQuery Table with Higher Write Limit (No Insert IDs)

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/usage/tables.rst

Shows how to insert rows into a BigQuery table, achieving a higher write limit by explicitly setting row insert IDs to `None`. This approach might lead to more duplicate inserts but can improve throughput for certain use cases.

```python
Code from file: `../samples/table_insert_rows_explicit_none_insert_ids.py` between `[START bigquery_table_insert_rows_explicit_none_insert_ids]` and `[END bigquery_table_insert_rows_explicit_none_insert_ids]`.
```

--------------------------------

### Remove client-side enum validation

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Client-side enum validation has been removed from the library. This change simplifies internal validation logic.

```APIDOC
Client: (Removed enum validation)
```

--------------------------------

### Breaking Change: `to_dataframe` Uses Nullable `Int64` and `boolean` Dtypes

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

The `to_dataframe` method now uses nullable `Int64` and `boolean` dtypes from pandas for integer and boolean columns, respectively. This change affects how null values are represented in DataFrames generated from BigQuery data.

```APIDOC
Method: google.cloud.bigquery.QueryJob.to_dataframe()
  Returns:
    pandas.DataFrame: Columns with integer data may now use `pandas.Int64Dtype`.
    pandas.DataFrame: Columns with boolean data may now use `pandas.BooleanDtype`.
```

--------------------------------

### Add is_nullable Property to SchemaField (Python BigQuery API)

Source: https://github.com/googleapis/python-bigquery/blob/main/CHANGELOG.md

Adds an `is_nullable` property to `SchemaField` objects. This property provides a direct and convenient way to check if a specific column in a BigQuery schema is nullable.

```APIDOC
SchemaField:
  is_nullable: bool
```

--------------------------------

### Add is_nullable property to SchemaField

Source: https://github.com/googleapis/python-bigquery/blob/main/docs/changelog.md

Adds an `is_nullable` property to the `SchemaField` class. This boolean property can be used to determine if a column defined by the schema field is nullable.

```APIDOC
SchemaField:
  is_nullable: bool
```

=== COMPLETE CONTENT === This response contains all available snippets from this library. No additional content exists. Do not make further requests.