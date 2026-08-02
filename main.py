import requests
import selectorlib
import smtplib
import ssl
import time


"INSERT INTO events VALUES (1, '2023-07-01', 'New York', 'Music Festival');"


URL = "http://programmer100.pythonanywhere.com/tours/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko)'
}

def scrape(url):
    """Scrape the page source from the URL"""
    response = requests.get(url, headers=HEADERS)
    source = response.text
    return source

def extract(source):
    """Extract data from the page source"""
    # Create an Extractor by reading from the YAML file
    #why yaml file? Because it allows us to define the extraction rules in a structured format, making it easier to maintain and update the extraction logic without changing the code. The YAML file contains the selectors and patterns needed to extract the desired data from the HTML source.
    extractor = selectorlib.Extractor.from_yaml_file("extract.yaml")
    value = extractor.extract(source)["tours"]
    return value

# def send_email():
#     """Send an email with the extracted data"""
#     # This function is a placeholder for sending an email.
#     # You can implement the email sending logic here using libraries like smtplib or any other email service.
#     print("Email sent!")


def store(extracted_data):
    """Store the extracted data in a file"""
    with open("data.txt", "a") as file:
        file.write(extracted_data)
    print("Data stored in data.txt")

def read(extracted_data):
    """Read the stored data from the file"""
    with open("data.txt", "r") as file:
        stored_data = file.read()
    return stored_data

def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "app8flask@gmail.com"
    password = "here_goes_your_gmail_password"

    receiver = "app8flask@gmail.com"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)
    print("Email was sent!")

if __name__ == "__main__":
    while True:
        print(scrape(URL))
        print(extract(scrape(URL)))
        store(extract(scrape(URL)))
        if extract(scrape(URL)) != "No upcoming tours":
            if extract(scrape(URL)) not in open("data.txt").read():
                send_email(message="hey new tour is available")
        time.sleep(10) # waits for 10 seconds before the next iteration
