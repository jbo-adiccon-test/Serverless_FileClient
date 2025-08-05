'''
This is a client that requests all files from 
'''





import requests
import os
import configparser


config= configparser.ConfigParser()
config.read("config.ini")
path= config["savepath"]["path"]
if os.path.exists(path):
    path=path
#print(path)


class client:
    
    def __init__(self,base_url,savepath):
        self.base_url=base_url
        self.savepath=savepath
    def get_all_files(self):
        rsp=requests.get(f"{self.base_url}/files") #Make a request to a web page, and print the response text:
        # print(type(rsp.text))   #str
        # print(type(rsp.json())) #dict
        return rsp.json().get("files",[])
    
    def get_file(self, filename):
        rsp=requests.get(f"{self.base_url}/content", params={"name":filename}) #stream:download the file in chunks , stream=True
        full_savepath = os.path.join(self.savepath, filename)
        print(full_savepath)
        with open(full_savepath, "wb") as f:
            f.write(rsp.content)
        print(f"{filename} saved in {full_savepath}")    

    def dl_all_files(self):
        for filename in self.get_all_files():
            self.get_file(filename)




# client=client("http://127.0.0.1:8000",path)
# client.dl_all_files()



