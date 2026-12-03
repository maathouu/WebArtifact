import requests
from .Error import DriverError



class WebDriver:

    def NewSession(Port,Browser):
        try:
            Resp = requests.post(f"http://127.0.0.1:{Port}/session", json={
                "capabilities": {
                    "alwaysMatch": {
                        "browserName": Browser
                    }
                }
            })
        except:
            None

        try:
            Data = Resp.json()
        except:
            None

        return Data


    def GetStatus(Port):
        Resp = requests.get(f"http://127.0.0.1:{Port}/status")
        Data = Resp.json()
        
        if not ("value" in Data and "ready" in Data["value"]):
            raise DriverError(f"Unexpected /status answer from the driver on port {self.UserData['Port']} : 'value.ready' is missing",
                              Details={"Port":self.UserData["Port"],"DriverAnswer":Data})
        
        return Data
        



# WebDriver.NewSession(4444,"firefox")
#WebDriver.GetStatus(4444)