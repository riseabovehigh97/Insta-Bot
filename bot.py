# -*- coding: utf-8 -*-
"""
Created on Tue Jun 16 16:00:55 2020

@author: Ali
"""


from selenium import webdriver
from time import sleep

class InstagramBot:
    

    def __init__(self, username=None, password=None):
        self.username = username
        self.password = password

        chromedriver ="F:\\C+\\Bots\\InstaBot\\Bot\\chromedriver"
        
        self.driver=webdriver.Chrome(chromedriver)
        
        self.login()


    def login(self):
        self.driver.get("https://www.instagram.com/accounts/login/")
        #username="AliKhan"
        #self.driver.get("https://www.facebook.com/")
        sleep(1)
        self.driver.find_element_by_xpath('//*[@id="react-root"]/section/main/div/article/div/div[1]/div/form/div[2]/div/label/input').send_keys(self.username)
        sleep(1)
        self.driver.find_element_by_xpath('//*[@id="react-root"]/section/main/div/article/div/div[1]/div/form/div[3]/div/label/input').send_keys(self.password)
        sleep(1)     
        self.driver.find_element_by_xpath('//*[@id="react-root"]/section/main/div/article/div/div[1]/div/form/div[4]/button').click()
        #self.driver.find_element_by_xpath('//*[@id="email"]').send_keys(self.username)
    
        #self.driver.find_element_by_xpath('//*[@id="pass"]').send_keys(self.password)  
        sleep(1)
        self.driver.find_element_by_xpath('//*[@id="react-root"]/section/nav[2]/div/div/div[2]/div/div/div[3]/svg').onclick()
        


if __name__ == '__main__':
    ig_bot=InstagramBot('user', 'pass')


