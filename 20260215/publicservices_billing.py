from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import getpass

def naturgy(url):

    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
    chrome_options.add_argument("--log-level=3") # CRITICAL level only
    chrome_options.binary_location = "C:\\chrome-win64\\chrome.exe"
    service = webdriver.ChromeService(executable_path="C:\\chromedriver-win64\\chromedriver.exe")

    with Chrome(service=service,options=chrome_options) as browser:
        browser.get(url)
        browser.implicitly_wait(10) 
        try:
        # 3. Locate the username and password elements
        # Common locators are by 'id', 'name', or 'xpath'.
        # You will need to inspect the target website to find the correct locators.
            username_field = browser.find_element(By.ID, "loginForm:userName")
            password_field = browser.find_element(By.NAME, "loginForm:password")
            #login_button = browser.find_element(By.XPATH, "//input[@type='submit' or @value='Login']") # Example using XPATH for a submit button
            login_button = browser.find_element(By.ID, "loginForm:j_idt79") # Example using XPATH for a submit button
    
            # Optional: Clear fields just in case they have pre-filled values
            username_field.clear()
            password_field.clear()
    
            # 4. Input the credentials
            username = input("Enter your username: ")
            password = getpass.getpass("Enter your password: ")
            username_field.send_keys(username)
            password_field.send_keys(password)
    
            # 5. Click the login button to submit the form
            login_button.click()
    
            # Optional: Verify successful login or stay logged in
            time.sleep(5) # Wait to see the result
            print("\nLogin successful (if credentials were correct).\n")
            browser.get("https://clientes.naturgy.com.pa/oficinavirtual/searchMyInvoiceList.xhtml")
            html = browser.page_source
            soup = BeautifulSoup(html, 'html.parser')
    
            s = soup.find('div', class_='ui-g-6 connection-menu')
            find_name = s.find('a').getText()
            print('Bienvenido/a: ' + find_name + '\n')
    
            s = soup.find(id='j_idt238_data').getText()
            print('Total deuda: ' + s + '\n')
            print('ULTIMOS 6 MESES: \n')
    
            s = soup.find(id='dataForm:billDataTable_data')
            bill = s.find_all('td')
    
            for link in s.find_all('tr'):
             print('Mes: ' + link.find_all('td')[0].text + '\nConsumo: ' + link.find_all('td')[1].text + '\nImporte: '+ link.find_all('td')[2].text + '\n')
    
        except Exception as e:
         print(f"An error occurred: {e}")

def idaan(url):
   
 chrome_options = Options()
 chrome_options.add_argument("--headless=new")
 chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
 chrome_options.add_argument("--log-level=3") # CRITICAL level only
 chrome_options.binary_location = "C:\\chrome-win64\\chrome.exe"
 service = webdriver.ChromeService(executable_path="C:\\chromedriver-win64\\chromedriver.exe")
 
 with Chrome(service=service,options=chrome_options) as browser:
     browser.get(url)
     browser.implicitly_wait(10) 
     try:
     # 3. Locate the username and password elements
     # Common locators are by 'id', 'name', or 'xpath'.
     # You will need to inspect the target website to find the correct locators.
         username_field = browser.find_element(By.ID, "edit-name")
         password_field = browser.find_element(By.NAME, "pass")
         login_button = browser.find_element(By.XPATH, "//input[@type='submit' or @value='Login']") # Example using XPATH for a submit button
 
         # Optional: Clear fields just in case they have pre-filled values
         username_field.clear()
         password_field.clear()
 
         # 4. Input the credentials
         username = input("Enter your username: ")
         password = getpass.getpass("Enter your password: ")
         username_field.send_keys(username)
         password_field.send_keys(password)
 
         # 5. Click the login button to submit the form
         login_button.click()
 
         # Optional: Verify successful login or stay logged in
         time.sleep(5) # Wait to see the result
         print("\nLogin successful (if credentials were correct).\n")
         html = browser.page_source
         soup = BeautifulSoup(html, 'html.parser')
 
         s = soup.find('div', class_='welcome-user')
         bill_owner = s.getText()
         print(bill_owner)
 
         #Bill Dates
         s = soup.find('div', class_='my-account--table my-account--dates')
         bill_title = s.find('tr').getText()
         print(bill_title)
         get_bill = s.find('tbody').find_all('td')#.get_text(strip=True)
         print('Fecha: ' + get_bill[0].text + '\nFecha de Vencimiento: ' + get_bill[1].text)
 
         #Bill IDAAN
         s = soup.find('div', class_='my-account--table my-account--idaan')
         bill_title = s.find('tr').getText()
         print(bill_title)
         get_bill = s.find('tbody').find_all('td')#.get_text(strip=True)
         print('Mes Corriente: ' + get_bill[0].text + '\nDeuda Total: ' + get_bill[1].text)
         water_bill = float(get_bill[0].text)
 
         #Bill Aseo
         s = soup.find('div', class_='my-account--table my-account--aseo')
         bill_title = s.find('tr').getText()
         print(bill_title)
         get_bill = s.find('tbody').find_all('td')#.get_text(strip=True)
         print('Mes Corriente: ' + get_bill[0].text + '\nDeuda Total: ' + get_bill[1].text)
 
         waste_bill = float(get_bill[0].text)
 
         total_bill = water_bill + waste_bill
 
         print('\nDeuda Total: ' +  str(total_bill))
 
 
     except Exception as e:
      print(f"An error occurred: {e}")

def service(service_sel):
    match service_sel:
        case 'naturgy':
             url = "https://clientes.naturgy.com.pa/oficinavirtual"
             naturgy(url)
        case 'idaan':
             url = "https://www.idaan.gob.pa/appcliente/user/login" #sys.argv[1]
             idaan(url)
        case _:
            return "Something's wrong with the selection"

service_sel = input("Enter your service selection: ")
service(service_sel)