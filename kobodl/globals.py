from typing import Union

from kobodl.settings import Settings

CONTEXT_SETTINGS = {
    "help_option_names": ["-h", "--help"],
}

class Globals:
    Settings: Union[Settings, None] = None
    Debug = False
