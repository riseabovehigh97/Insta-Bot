# -*- coding: utf-8 -*-
"""
Created on Fri Jul 10 00:51:14 2020

@author: Ali
"""

from instabot import Bot 
import time

bot = Bot() 


bot.login(username = "USER",password = "Pass") 


time.sleep(5)
c="F:\\C+\\Bots\\123.jpg"

bot.upload_photo(c, caption="Aye Mazayy mazayyy") 

