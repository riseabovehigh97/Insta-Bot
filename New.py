from selenium import webdriver
from time import sleep
from credentials import username, password
import sys


class InstaBot:
    def __init__(self, username, password):
        chromedriver ="F:\\C+\\Bots\\fbBot\\chromedriver"
        
        self.driver=webdriver.Chrome(chromedriver)
        self.username = username
        self.driver.get("https://instagram.com")
        sleep(2)
        # self.driver.find_element_by_xpath("//a[contains(text(), 'Log in')]").click()
        # sleep(2)
        self.driver.find_element_by_xpath("//input[@name=\"username\"]").send_keys(username)
        self.driver.find_element_by_xpath("//input[@name=\"password\"]").send_keys(password)
        self.driver.find_element_by_xpath('//button[@type="submit"]').click()
        sleep(6)
        # self.driver.find_element_by_xpath("//button[contains(text(), 'Not Now')]").click()
        # sleep(2)
        self.driver.find_element_by_xpath('/html/body/div[1]/section/main/div/div/div/div/button').click()
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/div[4]/div/div/div/div[3]/button[2]').click()
        sleep(2)
        self.driver.find_element_by_xpath('/html/body/div[1]/section/main/section/div[3]/div[1]/div/div[2]/div[1]/a').click()
        sleep(2)
        #self.driver.find_element_by_xpath("xpath")

    def get_unfollowers(self):
        #self.driver.find_element_by_xpath("/html/body/div[1]/section/main/section/div[3]/div[1]/div/div[2]/div[1]/a".format(self.username)).click()
        sleep(3)
        self.driver.find_element_by_xpath("/html/body/div[1]/section/main/div/header/section/ul/li[3]").click()
        following = self._get_names()
        #followers
        self.driver.find_element_by_xpath("/html/body/div[1]/section/main/div/header/section/ul/li[2]").click()
        followers = self._get_names()
        not_following_back = [user for user in following if user not in followers]
        print(not_following_back)
        count=0
        for name in not_following_back:
            #count=count+1
            #print(count)
            #if(count<=10):
            sleep(5)
            self.unfollowWithUsername(name)
            count=count+1
            #else:
        self.driver.close()
        sys.exit()        

    def _get_names(self):
        sleep(2)
        scroll_box = self.driver.find_element_by_xpath("/html/body/div[4]/div/div/div[2]")
        prev_height, height = 0, 1
        while prev_height != height:
            prev_height = height
            sleep(3)
            height = self.driver.execute_script("""arguments[0].scrollTo(0, arguments[0].scrollHeight);return arguments[0].scrollHeight;""", scroll_box)
        links = scroll_box.find_elements_by_tag_name('a')
        names = [name.text for name in links if name.text != '']
        self.driver.find_element_by_xpath("/html/body/div[4]/div/div/div[1]/div/div[2]/button/div").click()
        return names
    
    def unfollowWithUsername(self, name):
     self.driver.get('https://www.instagram.com/' + name + '/')
     sleep(2)
     followButton = self.driver.find_element_by_css_selector('button')
     if (followButton.text == 'Message'):
         try:
             sleep(5)
             self.driver.find_element_by_xpath("/html/body/div[1]/section/main/div/header/section/div[1]/div[2]/div/span/span[1]/button").click()
             #followButton.click()
             sleep(10)
             self.driver.find_element_by_xpath("/html/body/div[4]/div/div/div/div[3]/button[1]").click()
             #self.driver.find_element_by_xpath("/html/body/div[1]/section/main/div/header/section/div[1]/div[3]/div/span/span[1]").click()
             #sleep(5)
             #self.driver.find_element_by_xpath("/html/body/div[4]/div/div/div/div[3]/button[1]").click()
             #confirmButton = self.driver.find_element_by_xpath('//button[text() = "Unfollow"]')
             #confirmButton.click()
             sleep(5)
             print("Done")
         except:
             try:
                 sleep(5)
                 self.driver.find_element_by_xpath("/html/body/div[1]/section/main/div/header/section/div[1]/div[2]/div/span/span[1]/button/div/span").click()
                 #followButton.click()
                 sleep(10)
                 self.driver.find_element_by_xpath("/html/body/div[4]/div/div/div/div[3]/button[1]").click()
                 #self.driver.find_element_by_xpath("/html/body/div[1]/section/main/div/header/section/div[1]/div[3]/div/span/span[1]").click()
                 #sleep(5)
                 #self.driver.find_element_by_xpath("/html/body/div[4]/div/div/div/div[3]/button[1]").click()
                 #confirmButton = self.driver.find_element_by_xpath('//button[text() = "Unfollow"]')
                 #confirmButton.click()
                 sleep(5)
                 print("Done")
             except:
                pass
     else:
         print("You are not following this user")
      

my_bot = InstaBot(username, password)
# try:
my_bot.get_unfollowers()
my_bot.driver.close()
# except:
#     my_bot.driver.close()