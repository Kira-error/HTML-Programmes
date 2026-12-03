from flask import Flask, render_template, request, session, redirect
app=Flask(__name__ , template_folder="source")
app.secret_key= "totf_secret_key"
@app.route("/")
def home():
    if "user" not in session:
        return redirect("/enter")
    return render_template("TOTF_2.html", user=session.get("user"))
@app.route("/enter", methods= ["GET", "POST"])
def enter():
    error=None
    if request.method == "POST":
        passcode= request.form["passcode"]
        if passcode=="7777":
            session.permanent=False
            session["user"]= "Kira"
            return redirect("/")
        else:
            error="Invalid username or password"
    return render_template("passcode.html", error=error)
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")
if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)

    



