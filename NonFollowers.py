# -*- coding: utf-8 -*-
"""
Created on Fri Jul 10 00:55:50 2020

@author: Ali
"""

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time
from time import sleep
import sys


Names=" "
class InstagramBot:
    
    
    
    def __init__(self, username, password):
        self.username = username
        self.password = password
        chromedriver ="F:\\C+\\Bots\\fbBot\\chromedriver"
        
        self.driver=webdriver.Chrome(chromedriver)
         
        self.login()
        sleep(5)
        self.driver.implicitly_wait(2)
        self.get_people()
        sys.exit()
    
   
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
       
    def get_people(self):
        self.driver.find_element_by_xpath('/html/body/div[1]/section/main/div/div/div/div/button').click()
        time.sleep(2)
        self.driver.find_element_by_xpath('/html/body/div[4]/div/div/div/div[3]/button[2]').click()
        time.sleep(2)
        self.driver.find_element_by_xpath('/html/body/div[1]/section/main/section/div[3]/div[1]/div/div[2]/div[1]/a').click()
        time.sleep(2)
        self.driver.find_element_by_xpath('/html/body/div[1]/section/main/div/header/section/ul/li[2]/a').click()
        time.sleep(1)
        sleep(2)
        scroll_box = self.driver.find_element_by_xpath("/html/body/div[4]/div/div[2]")
        prev_height, height = 0, 1
        while prev_height != height:
            prev_height = height
            sleep(3)
            height = self.driver.execute_script("""arguments[0].scrollTo(0, arguments[0].scrollHeight);return arguments[0].scrollHeight;""", scroll_box)
            links = scroll_box.find_elements_by_tag_name('a')
            names = [name.text for name in links if name.text != '']
        close = self.driver.find_element_by_xpath("/html/body/div[4]/div/div[1]/div/div[2]/button")
        close.click()
        return names
    
        # not_following_back = [user for user in following if user not in followers]
        # print(not_following_back)

    # def NonFollowers(self):
    #     self.driver.find_element_by_xpath('/html/body/div[1]/section/main/div/div/div/div/button').click()
    #     time.sleep(2)
    #     self.driver.find_element_by_xpath('/html/body/div[4]/div/div/div/div[3]/button[2]').click()
    #     time.sleep(2)
    #     self.driver.find_element_by_xpath('/html/body/div[1]/section/main/section/div[3]/div[1]/div/div[2]/div[1]/a').click()
    #     time.sleep(2)
    #     self.driver.find_element_by_xpath('/html/body/div[1]/section/main/div/header/section/ul/li[2]/a').click()
    #     time.sleep(1)
    #     # Workbook() takes one, non-optional, argument  
    #     # which is the filename that we want to create. 
    #     #workbook = xlsxwriter.Workbook('links.xlsx') 
          
    #     # The workbook object is then used to add new  
    #     # worksheet via the add_worksheet() method. 
    #     #worksheet = workbook.add_worksheet() 
        
    #     UserIds=[]
    #     Followers=[]
    #     #column=0
    #     #find_href = self.driver.find_elements_by_xpath('/html/body/div[1]/div[3]/div[1]/div/div[1]/div[1]/div[1]/div/div[1]/div/div/div[3]/div[2]/div[1]/a')
    #     find_href = self.driver.find_elements_by_class_name('_0imsa')
    #     for my_href in find_href:
    #     #print(my_href.get_attribute("href"))
    #     # write operation perform   
    #         time.sleep(1)
    #         UserIds.append(my_href.get_attribute("title")) 
          
    #     # incrementing the value of row by one 
    #     # with each iteratons. 
        
          
    #     #workbook.close() 
    #     print(UserIds)
    #     print("Saved successfully")
    #     time.sleep(5)
    #     ToUnfollow=[]
    #     Followers=UserIds
    #     for f in Followers:
    #         if f==Names:
    #             pass
    #         else:
    #             ToUnfollow=f
    #             print(ToUnfollow)


if __name__ == "__main__":

    ig_bot=InstagramBot("user", "pass")