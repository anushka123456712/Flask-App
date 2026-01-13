from flask import Flask

app= Flask(__name__)

@app.route("/")
def home():
   return "Hello World!!!"

@app.route("/blog")
def blog():
    return "Welcome to my blog!!!"

@app.route("/about")
def info():
    name="Anushka"
    city="Dehradun"
    txt=f" Hi!! My name is {name}. I belong to {city}"
    return(txt)

if __name__=="__main__":
 app.run()
