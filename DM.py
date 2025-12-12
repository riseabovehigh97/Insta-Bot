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
        time.sleep(2)
        driver.find_element_by_xpath('/html/body/div[1]/section/nav/div[2]/div/div/div[3]/div/div[4]/a').click()
        time.sleep(2)
        x=driver.find_elements_by_class_name('H_sJK')
        #print(x)
        Collects=[]
        
        
        for notifications in x:
            time.sleep(1)
            y=notifications.find_element_by_class_name('YFq-A').text
            if "started following you" in y:
              #   Collects.append(match)
            
                Collects.append(y)
        
       
           
        print(Collects)
        Users=[]
        for s in Collects:
            s=s.split()[0]
            Users.append(s)
            
        print(Users)    
        time.sleep(2)
        driver.refresh()
        time.sleep(1)
        i=0
        for se in Users:
            if i>=1:
                time.sleep(5)
                driver.implicitly_wait(5)
                driver.find_element_by_xpath('/html/body/div[1]/section/div/div[1]/div/div[2]').click()
                time.sleep(2)
                driver.find_element_by_xpath('/html/body/div[1]/section/div/div[1]/div/div[2]/input').send_keys(se)
                time.sleep(2)
                driver.find_element_by_xpath('/html/body/div[1]/section/div/div[1]/div/div[2]/div[3]/div[2]/div/a/div').click()
                time.sleep(5)
                driver.implicitly_wait(5)
                #check if we are allowed to text or not 
                try:
                    if driver.find_element_by_xpath('/html/body/div[1]/section/main/div/header/section/div[1]/div[1]/div/button'):
                        driver.find_element_by_xpath('/html/body/div[1]/section/main/div/header/section/div[1]/div[1]/div/button').click()
                        time.sleep(2)
                        driver.implicitly_wait(2)
                        #if driver.find_element_by_xpath('/html/body/div[4]/div/div/div/div[3]/button[2]'):
                         #   driver.find_element_by_xpath('/html/body/div[4]/div/div/div/div[3]/button[2]').click()
                        time.sleep(2)        
                        name=driver.find_element_by_xpath('/html/body/div[1]/section/div/div[2]/div/div/div[2]/div[1]/div/div/div[2]/div/div[2]/button/div/div/div').text
                        driver.find_element_by_xpath('/html/body/div[1]/section/div/div[2]/div/div/div[2]/div[2]/div/div[2]/div/div/div[2]').click()
                        time.sleep(2)
                        driver.find_element_by_xpath('/html/body/div[1]/section/div/div[2]/div/div/div[2]/div[2]/div/div[2]/div/div/div[2]/textarea').send_keys("@"+name+" helloooooo")
                        driver.find_element_by_xpath('/html/body/div[1]/section/div/div[2]/div/div/div[2]/div[2]/div/div[2]/div/div/div[3]/button').click()
                        time.sleep(5)
                        driver.implicitly_wait(5)
                        
                    else:
                        followButton = driver.find_element_by_css_selector('button')
                        if (followButton.text != 'Following'):
                            followButton.click()
                            time.sleep(2)
                        else:
                            print("You are already following this user")
                        pass
                except Exception as e:
                     #print(e)
                    followButton = driver.find_element_by_css_selector('button')
                    if (followButton.text != 'Following'):
                        followButton.click()
                        time.sleep(2)
                    else:
                        print("You are already following this user")
                         
         
                i+=1
            else:
                pass
            if i==0:    
                driver.find_element_by_xpath('/html/body/div[1]/section/nav/div[2]/div/div/div[2]').click()
                time.sleep(2)
                driver.find_element_by_xpath('/html/body/div[1]/section/nav/div[2]/div/div/div[2]/input').send_keys(se)
                time.sleep(2)
                driver.find_element_by_xpath('/html/body/div[1]/section/nav/div[2]/div/div/div[2]/div[3]/div[2]/div/a[1]/div/div[2]/div').click()
                #driver.implicitly_wait(5)
                #time.sleep(3)
                time.sleep(2)
                try:
                    if driver.find_element_by_xpath('/html/body/div[1]/section/main/div/header/section/div[1]/div[1]/div/button'):
                        driver.find_element_by_xpath('/html/body/div[1]/section/main/div/header/section/div[1]/div[1]/div/button').click()
                        time.sleep(2)
                        driver.implicitly_wait(2)
                        if driver.find_element_by_xpath('/html/body/div[4]/div/div/div/div[3]/button[2]'):
                            driver.find_element_by_xpath('/html/body/div[4]/div/div/div/div[3]/button[2]').click()
                        time.sleep(2)        
                        name=driver.find_element_by_xpath('/html/body/div[1]/section/div/div[2]/div/div/div[2]/div[1]/div/div/div[2]/div/div[2]/button/div/div/div').text
                        driver.find_element_by_xpath('/html/body/div[1]/section/div/div[2]/div/div/div[2]/div[2]/div/div[2]/div/div/div[2]').click()
                        time.sleep(2)
                        driver.find_element_by_xpath('/html/body/div[1]/section/div/div[2]/div/div/div[2]/div[2]/div/div[2]/div/div/div[2]/textarea').send_keys("@"+name+" helloooooo")
                        driver.find_element_by_xpath('/html/body/div[1]/section/div/div[2]/div/div/div[2]/div[2]/div/div[2]/div/div/div[3]/button').click()
                        time.sleep(5)
                        driver.implicitly_wait(5)
                        i+=1
                    else:
                        followButton = driver.find_element_by_css_selector('button')
                        if (followButton.text != 'Following'):
                            followButton.click()
                            time.sleep(2)
                        else:
                            print("You are already following this user")
                except Exception as e:
                    #print(e)
                    followButton = driver.find_element_by_css_selector('button')
                    if (followButton.text != 'Following'):
                        followButton.click()
                        time.sleep(2)
                    else:
                        print("You are already following this user")
        
        
        
        
if __name__ == "__main__":

    username = "user"
    password = "pass"

    ig = InstagramBot(username, password)
    ig.login()
    time.sleep(5)
    ig.driver.implicitly_wait(2)
    ig.Check()
    ig.driver.close()