import os

import eel
from engine.features import *
from engine.command import *
from engine.auth import recoganize
def start():
     
   eel.init("www")
   playAssistantSound()
   @eel.expose
   def init():
      # subprocess.call([r'device.bat'])
      eel.hideLoader() 
      speak("Ready to judge your face...just kidding,Authenticating")
      flag = recoganize.AuthenticateFace()
      if flag == 1:
         eel.hideFaceAuth()
         speak("Identified confirmed... beauty verified")
         eel.hideFaceAuthSuccess()
         speak("Hey! Congrats...you successfully woke me up")
         eel.hideStart()
         playAssistantSound()
      else:
         speak("Oops! Not you..")   

    
   flag = recoganize.AuthenticateFace()

   os.system('start msedge.exe --app="http://localhost:8000/index.html"')

   eel.start('index.html', mode=None, host='localhost', block=True)