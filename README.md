 # **Code explanation**
This is a client that requests all files from a directory. The path of this directory is given in config.ini of the server.
After creating a list of all files in the folder, it iterates through them and downloads them and writes them in a folder 
which its path is given in client config.ini

## Read all files
This part uses `configpasrser´ from Configparser library to read the path of the folder in which we want to save the files we have 
fetched from the server.
This way we can update the config.ini without modifying our Python code.

``` python
import Configparser
config= configparser.ConfigParser()
config.read("config.ini")
path= config["savepath"]["path"] # Access section:savepath and key:path and gives  its value:path

```
## Class client
Requires base URL which is the address of the server and savepath which is the path from config.ini and the files will be saved there.
``` python
class client:
    
    def __init__(self,base_url:str,savepath:str):
        self.base_url=base_url
        self.savepath=savepath
```

### Get all files
Simple get command to get the all file names and return them in a list.
``` python

    def get_all_files(self):
        rsp=requests.get(f"{self.base_url}/files") #Make a request to a web page, and print the response text:
        return rsp.json().get("files",[])

```

### Get the content of one file and save it in savepath
Uses requests library to get the content a file  when providing its name. Then writes them in a folder in savepath.

``` python 

    def get_file(self, filename):
        rsp=requests.get(f"{self.base_url}/content", params={"name":filename}) #stream:download the file in chunks , stream=True
        full_savepath = os.path.join(self.savepath, filename)
        print(full_savepath)
        with open(full_savepath, "wb") as f:
            f.write(rsp.content)
        print(f"{filename} saved in {full_savepath}")    

```
### Iterate through all files and save them all
Calls get_file() for each file in the list of files created by get_all_files()
```python
    def dl_all_files(self):
        for filename in self.get_all_files():
            self.get_file(filename)

```
# **How to run the code**
## Start the FastAPI server 
1. Open "config.ini" of the server and update the path to where it should read data from.
2. In "server.py" open terminal
   - Type: uvicorn server:app --reload to start the FastApi
   - Copy the given URL that the server is running on. It is the base URL that should be passed to client.
## Creat client instance
3. Open "config.ini" of the client and update the path to where you want to save the data.
4. Creat a client: 
```python
client=client("base_url",path) # The path is already given from "config.ini", base_url is a string and is the URL copied from the server
```
5. Call the function that activates client:
```python
client.dl_all_files()
```

