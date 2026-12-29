# this that html as an url link  and run it through flask
from flask import Flask, render_template

app = Flask(__name__)


# create a dictionary that hold all of the projects
projects = []

# take the user to homepage of the website
@ app.route("/")
# open the html url that was given
def home ():
    return render_template("index.html")


# make an route that connects to where all of the project will be held together
@app.route("/projects")

# this will make opening where all of the projects will be housed
def projects ():
    return render_template("projects.html")


# check the server only if it  has a file it run 
if __name__ == "__main__":
    app.run( debug=True)


