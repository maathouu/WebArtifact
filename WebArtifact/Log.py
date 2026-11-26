import time
import os

def SayDict(Var):
    Result = []
    Id = 1
    MaxLent = 0

    for item in Var:
        if len(item) > MaxLent:MaxLent = len(item)

    for item in Var:
        Signe1 = "└" if len(Var) == Id else "├"
        Signe2 = " " if len(Var) == Id else "│"

        if type(Var[item]) == dict: 
            Result.append(f"{Signe1}─ {item}\n")
            Temp = SayDict(Var[item])
            for SubItem in Temp:
                Result.append(f"{Signe2}  {SubItem}")
        else:
            Result.append(f"{Signe1}─ {item:<{MaxLent}} : {Var[item]}\n")
        Id += 1
    return Result


class ConsoleColor:
    HEADER = '\033[95m'
    
    CYAN = '\033[96m'                   # New Categorie
    GREEN = '\033[92m'                  # Title
    RED = '\033[31m'                    # Error
    YELLOW = '\033[33m'                 # Warning / import info
    BLUE = '\033[34m'                   # 
    PURPLE = '\033[35m'                 # Env/External Settings
    PINK = '\033[38;2;255;105;180m'     # User Settings
    ORANGE = '\033[38;2;255;165;0m'     # Value calculated by the function ( like time )
 
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


class LogManager:
    def __init__(self,BaseCategory="None",mode="normal",save="console"):
        
        self.Version = "26-11-2026.0"
        self.Save = save
        self.Category = "None"
        self.ErrorCategory = "None"
        
        if self.Save in ("file","both"):
            if not os.path.isdir("Log"):
                os.makedirs("Log")
            if mode == "normal":
                self.File = f"{time.strftime('%Y-%m-%d_%H:%M', time.localtime())}.log"
            elif mode == "test":
                self.File = "Log/Test.log"
            with open(self.File,"w") as TempFile:
                TempFile.write("")

        self.Changecategory(BaseCategory)
        self.Say(f"Module loaded - version : ",(self.Version,ConsoleColor.PURPLE),Title="Log")

    def Changecategory(self,Com):
        self.Say("━━ ",(Com,ConsoleColor.CYAN)," ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",Prefix=False,StartSpace=1)
        self.Category = Com

    def Say(self,*Message,Title="",Prefix=True,StartSpace=0):
        
        if Prefix:  Prefix = ((f"{time.strftime('%H:%M:%S',time.localtime())}  ",ConsoleColor.BOLD),(f"{Title:<20}",ConsoleColor.GREEN))
        else:       Prefix = ()

        if StartSpace > 0 : Prefix = ("\n"*StartSpace,)+Prefix

        if self.Save in ("file","both"):
            RawMessage = ""
            for word in Prefix+Message:
                
                if type(word) == str:   RawMessage += word
                else:                   RawMessage += word[0]

            with open(self.File, "a",encoding="utf-8") as File:
                File.write(RawMessage+"\n")    

        if self.Save in ("console","both"):
            for word in Prefix+Message:
                
                if type(word) != str:   print(word[1]+word[0]+ConsoleColor.END,end="")
                else:                   print(word,end="")
            print()