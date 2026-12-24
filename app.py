# this that html as an url link  and run it through flask
from flask import Flask

app = Flask(__name__)

# take the user to homepage of the website
@ app.route("/")

# open the html url that was given
def home ():
    return " Engineering Portfolio Website"
# check the server only if it  has a file it run 
if __name__ == "__main__":
    app.run( debug=True)
