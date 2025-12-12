# -*- coding: utf-8 -*-
"""
Created on Tue Jul 21 04:01:36 2020

@author: Ali
"""


from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time
import sys





class InstagramBot:

    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.driver = webdriver.Chrome()
        
        self.login()
        time.sleep(5)
        self.followWithUsername1("Ali")
        

        
    def followWithUsername1(self, username):
        driver=self.driver
        driver.get('https://www.instagram.com/' + username + '/')
        time.sleep(2)
        followButton = driver.find_element_by_css_selector('button')
        if (followButton.text != 'Following'):
            followButton.click()
            time.sleep(2)
        else:
            print("You are already following this user")

    def login(self):
        driver = self.driver
        driver.get("https://www.instagram.com/")
        time.sleep(2)
        #login_button = driver.find_element_by_xpath("//a[@href='/accounts/login/?source=auth_switcher']")
        #login_button.click()
        #time.sleep(2)
        user_name_elem = driver.find_element_by_xpath("//input[@name='username']")
        user_name_elem.clear()
        user_name_elem.send_keys(self.username)
        passworword_elem = driver.find_element_by_xpath("//input[@name='password']")
        passworword_elem.clear()
        passworword_elem.send_keys(self.password)
        passworword_elem.send_keys(Keys.RETURN)
        time.sleep(2)
        
        
        
if __name__ == "__main__":

    username = "user"
    password = "pass"

    ig = InstagramBot(username, password)