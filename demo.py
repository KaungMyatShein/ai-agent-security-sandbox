from security import *
import json
if __name__ == "__main__":
    print(json.dumps(execute('reader','shell','public'), indent=2))
