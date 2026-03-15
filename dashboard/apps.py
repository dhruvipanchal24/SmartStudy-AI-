from django.apps import AppConfig
# from flask import Flask,render_template,request

# app = Flask(__name__)

# def generate_assi(topic):
#     return f"""
#     Assingment Topic:{topic}

#     Introduction : 
#     {topic} is an important concept in modern technology.

#     Defination :
#     {topic} referes to a concept related to {topic.lower()}.

#     Explanation :
#      {topic} is widely used and has many apllications.

#     Advantages :
#     -Easy to Use.
#     -Efficient
#     -Useful

#     Conclusion :
#     {topic} is very important.

#     """
# @app.route("/",methods= ["GET","POST"])
# def home():
#     assingment = ""
#     if request.method=="POST":
#         topic = request.form["topic"]
#         assingment = generate_assi(topic)
#     return render_template("ai_assin.html",assingment=assingment)
# app.run(debug=True)


class DashboardConfig(AppConfig):
    name = 'dashboard'
