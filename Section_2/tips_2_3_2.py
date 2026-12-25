from selenium import webdriver
from selenium.webdriver.common.by import By

# Для alert с одной кнопкой
alert = browser.switch_to.alert
alert.accept()
alert_text = alert.text

#Для alert с двумя кнопками
confirm = browser.switch_to.alert
confirm.accept() #button OK
confirm.dismiss() #button cancel

#Для alert с вводом текста
prompt = browser.switch_to.alert
prompt.send_keys("My answer")
prompt.accept()

#переключение на другую вкладку
first_window = browser.window_handles[0] #имя первой вкладки
new_window = browser.window_handles[1] #имя второй вкладки
browser.switch_to.window(new_window) #переключение на вторую вкладку
