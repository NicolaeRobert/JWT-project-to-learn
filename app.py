from flask import Flask, request, render_template, url_for, redirect, jsonify
from datetime import datetime, timedelta
from dotenv import load_dotenv
import jwt
import os


#Load the env file that contains the secret for signing the JWT(JSON Web Token)
load_dotenv()

#Create the instance of the app
app=Flask(__name__)

#The route where the user gets the first time
@app.route("/",methods=["GET","POST"])
def login():
    #If the method is get return that page, otherwise redirect to the page that shows the payload with the token as parameter
    if request.method=='GET':
        return render_template('login.html')
    elif request.method=="POST":
        #The payload that has a username, an email and an expiary date/time
        payload={
            "username": request.form["username"],
            "email": request.form["email"],
            "exp": datetime.now() + timedelta(minutes=5)
        }
        #Create the JWT
        token=jwt.encode(payload,os.getenv("SECRET"),'HS256')

        #Create the final url where we redirect the user
        final_url=url_for('show_token',token=token)

        return redirect(final_url)

#The route where the user is redirected and show the info if the token is good
@app.route("/show_token")
def show_token():
    token=request.args["token"]
    #Here we test the valability of the token received as parameter
    try:
        decoded_payload=jwt.decode(token,os.getenv("SECRET"),'HS256')
    except jwt.ExpiredSignatureError:
        return "The token is expired."
    except jwt.InvalidTokenError:
        return "The token or signature mismatched."
    
    return jsonify(decoded_payload)


#Execute the app
if __name__=='__main__':
    app.run(debug=True)