# econdatapy

Python package for downloading data from [www.econdata.co.za](https://www.econdata.co.za).

## Installation

Install a tagged release from GitHub **(recommended)**, [see](https://github.com/coderaanalytics/econdatapy/tags)

```
pip install "git+https://github.com/coderaanalytics/econdatapy.git@0.2.0"
```

Or install the latest version from the master branch

```
pip install "git+https://github.com/coderaanalytics/econdatapy.git"
```

To upgrade an existing installation, add `--upgrade` to either command. To install from a local clone, run `pip install path/to/econdatapy`.

The package requires Python 3.8 or later and installs its dependencies (`pandas`, `pytz` and `requests`) automatically. If you are having issues getting the code below to work, please make sure that these dependencies are up to date.

## Connecting to econdata.co.za

Reading data from [www.econdata.co.za](https://www.econdata.co.za) requires an API key. To get your API key, log in to the web application and click on the *API key* button on the top left of the page.

When you first call `read.dataset` a dialogue box will ask for your API key (if `tkinter` is unavailable you will be prompted in the terminal instead). Paste your key and click *Submit*. The key is remembered for the rest of the Python session.

Alternatively, you can set the `ECONDATA_APIKEY` environment variable to skip the prompt, e.g. in your shell

```
export ECONDATA_APIKEY=your_api_key
```

or from Python, before the first call to `read.dataset`

```
>>> import os
>>> os.environ["ECONDATA_APIKEY"] = "your_api_key"
```

**Upgrading from 0.1.0:** the API token from the *Account* page and service account credentials (`ECONDATA_CREDENTIALS`) are no longer supported, and `pyjwt` is no longer a dependency. If `ECONDATA_CREDENTIALS` is still set and `ECONDATA_APIKEY` is not, econdatapy will raise an error - replace it with `ECONDATA_APIKEY`.

## Example

```
>>> from econdatapy import read

>>> x = read.dataset("MINING")
Fetching dataset(s) - MINING

Processing data set: ECONDATA-MINING-1.1.0

>>> x["metadata"]
{'description': ['en', 'This statistical release contains detailed information regarding indices of the physical volume of mining production and the total value of mineral sales according to mining divisions and mineral groups, on a monthly basis.'], 'name': ['en', 'Mining'], 'SOURCE_DATASET': 'P2041', 'id': 'MINING', 'annotations': [{'value': '46', 'type': 'number', 'id': 'series-count'}], 'dataflow': ['#sdmx.infomodel.datastructure.DataflowRef', {'agencyid': 'ECONDATA', 'id': 'MINING', 'version': '1.1.0'}], 'version': '1.1.0', 'agencyid': 'ECONDATA'}

>>> y = x["data"]

>>> y["MIN001.I.N"]
    TIME_PERIOD  OBS_VALUE
0    1980-01-01      105.2
1    1980-02-01      105.6
2    1980-03-01      105.1
3    1980-04-01      105.8
4    1980-05-01      108.7
..          ...        ...
556  2026-05-01       93.3
557  2026-06-01       96.4
558  2026-07-01       92.0
559  2026-08-01       89.7
560  2026-09-01       91.2

[561 rows x 2 columns]

>>> y["MIN001.I.N"].metadata
{'MNEMONIC': 'MIN001', 'FREQ': 'M', 'BASE_PER': '2019', 'series-key': 'MIN001.I.N', 'MEASURE': 'I', 'SEASONAL_ADJUST': 'N', 'UNIT_MEASURE': 'Index', 'SOURCE_IDENTIFIER': 'FMP20000', 'LABEL': 'Total, gold included'}
```
