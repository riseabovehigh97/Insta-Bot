# -*- coding: utf-8 -*-
"""
Created on Mon Jul 13 22:01:43 2020

@author: Ali
"""

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

class InstagramBot:
    
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.driver = webdriver.Chrome()
    
    
    
    def login(self):
        driver = self.driver
        driver.get("https://www.instagram.com/")
        time.sleep(2)
        user_name_elem = driver.find_element_by_xpath("//input[@name='username']")
        user_name_elem.clear()
        user_name_elem.send_keys(self.username)
        passworword_elem = driver.find_element_by_xpath("//input[@name='password']")
        passworword_elem.clear()
        passworword_elem.send_keys(self.password)
        passworword_elem.send_keys(Keys.RETURN)
        time.sleep(2)
     
        
    def Check(self):
        driver = self.driver
        driver.find_element_by_xpath('/html/body/div[1]/section/nav/div[2]/div/div/div[3]/div/div[4]/a').click()
        x=driver.find_elements_by_class_name('H_sJK')
        #print(x)
        Collects=[]
        
        
        for notifications in x:
            time.sleep(1)
            y=notifications.find_element_by_class_name('YFq-A').text
            if "started following you" in y:
              #   Collects.append(match)
            
                Collects.append(y)
        
        #for match in Collects:
             #if "started following you" in Collects:
              #   Collects.append(match)
           
        print(Collects)
        Users=[]
        for s in Collects:
            s=s.split()[0]
            Users.append(s)
            
        print(Users)    
        time.sleep(2)
        driver.find_element_by_xpath('/html/body/div[1]/section/nav/div[2]/div/div/div[2]/input').click()     
        time.sleep(2)
        driver.find_element_by_xpath('/html/body/div[1]/section/nav/div[2]/div/div/div[2]/input').click()    
        
        
        
        
        
if __name__ == "__main__":

    username = "user"
    password = "pass"

    ig = InstagramBot(username, password)
    ig.login()
    time.sleep(5)
    ig.driver.implicitly_wait(2)
    ig.Check()
