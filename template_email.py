

def logo_image():
    with open('logo.jpg','rb') as logo:
        return logo.read()

def banner_image():
    with open('pic.jpg','rb') as banner:
        return banner.read()

def template():
    with open("email.html", "r", encoding="utf-8") as file:
       return file.read()