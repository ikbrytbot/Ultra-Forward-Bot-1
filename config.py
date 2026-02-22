import datetime
from os import environ 

#Dont Remove My Credit @Silicon_Bot_Update 
#This Repo Is By @Silicon_Official 
# For Any Kind Of Error Ask Us In Support Group @Silicon_Botz 

class Config:
    API_ID = environ.get("API_ID", "36464925")
    API_HASH = environ.get("API_HASH", "942f6440a3ab83321135d7c1927aba0a")
    BOT_TOKEN = environ.get("BOT_TOKEN", "8518141013:AAFeviG1vD59bequrumg1L9RFPrSAlVp7Ng") 
    BOT_SESSION = environ.get("BOT_SESSION", "Lightfrwdbot") 
    DATABASE_URI = environ.get("DATABASE", "mongodb+srv://anujedits:anujedits@cluster0.srnuyk3.mongodb.net/?appName=Cluster0")
    DATABASE_NAME = environ.get("DATABASE_NAME", "Cluster0")
    BOT_OWNER_ID = [int(id) for id in environ.get("BOT_OWNER_ID", '8422190094').split()]
    LOG_CHANNEL = int(environ.get('LOG_CHANNEL', '-1003386075651'))
    FORCE_SUB_CHANNEL = environ.get("FORCE_SUB_CHANNEL", "https://t.me/AkmovieVerse") 
    FORCE_SUB_ON = environ.get("FORCE_SUB_ON", "True")
    PORT = environ.get('PORT', '8080')
    
#Dont Remove My Credit @Silicon_Bot_Update 
#This Repo Is By @Silicon_Official 
# For Any Kind Of Error Ask Us In Support Group @Silicon_Botz 

   
class temp(object): 
    lock = {}
    CANCEL = {}
    forwardings = 0
    BANNED_USERS = []
    IS_FRWD_CHAT = []
    
#Dont Remove My Credit @Silicon_Bot_Update 
#This Repo Is By @Silicon_Official 
# For Any Kind Of Error Ask Us In Support Group @Silicon_Botz 
