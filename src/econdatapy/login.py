import os
from econdatapy import dialogue

def helper():
    if os.environ.get("ECONDATA_APIKEY"):
        apikey = os.environ["ECONDATA_APIKEY"]
    elif os.environ.get("ECONDATA_CREDENTIALS"):
        raise Exception("Credentials login has been deprecated. "
                        "Please obtain an API key from econdata.co.za, "
                        "and set the environment var ECONDATA_APIKEY=your_key")
    else:
        apikey = dialogue.econdata_apikey()
    if not apikey:
        raise Exception("No EconData API key provided")
    return("Bearer " + apikey)
