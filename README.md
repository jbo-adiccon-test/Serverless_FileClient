 # **Code explanation**
This is a FastAPI that reads all files in a certain folder on the PC
and returns any arbitrary content when its name is given.

## Read all files
This part uses `configpasrser´ from Configparser library to read all the files 
in the folder which its path is written in "config.ini".
This way we can update the config.ini without modifying our Python code.

``` python
import Configparser
config= configparser.ConfigParser()
config.read("config.ini")
path= config["files"]["path"] # Access section:files and key:path and gives  its value:path

# This part checks if the path actually exits and return an error if not:
import os
if os.path.exists(path): 
    path=path
else:
    print("oops! wroooong path!But iluvu anyways its ok!")

```
## Creat an object of FastAPI
``` python
from fastapi import FastAPI
app = FastAPI()  
```

## Get all files
Simple get command to get the files and return them in a dictionary in a jason.
``` python

@app.get("/files")  # Defines a GET endpoint at /files
def get_files():
    files_list=os.listdir(path)
    return {"files":files_list}
```

## Get the content of the files
get command to get the content of any file when providing its name

``` python 

from fastapi import Query
#  Used to define and validate query parameters in endpoints

from fastapi.responses import FileResponse
# FileResponse is used to return files of any format(image,jason,etc.) as downloadable responses

@app.get("/content")  
def get_content(name: str=Query(...)):
    #Tells FastAPI "this value should come from the URL as a query parameter.
    content_path=os.path.join(path,name)
    return FileResponse(content_path)

```
# **How to run the code**
## Start the FastAPI server 

1. Open "config.ini" and update the path to your folder
2. In "main.py" open terminal
   - Check that the current directory is the directory in which main.py is     written
   - Install uvicorn : pip install uvicorn
   - Type: uvicorn main:app --reload to start the FastApi
   - Copy the given URL that the server is running on.

## CLI Access
You can directly access the following endpoints by appending them to the base URL and type it in the terminal using curl commands:

- `/files` — Returns a list of files
Example: `curl http://127.0.0.1:8000/files`

- `/content` — Returns content information
Example URL: `http://127.0.0.1:8000/content?name="try.txt"`

- **Examples Overview**

<img src="terminal_pic.png" alt="terminal overview" width=800>


## GUI (Swagger UI) Access
FastAPI automatically generates interactive API documentation using Swagger UI.
- Access it by adding `/docs` to the base URL and open it on your browser.
Example URL: `http://127.0.0.1:8000/docs`
- You can then execute Get commands and see results

- **Example Overview**


<img src="GUI_pic.png" alt="GUI" width="800"/>

