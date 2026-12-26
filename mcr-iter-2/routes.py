from flask import *
import json
from classes import *

app = Flask(__name__)
app.debug = True
app.secret_key = "REMOVED"

# Make a way that the creator knows if a person tryed to access to creator page
# Make a report of who are the people that comes to the website
# SU
@app.route("/")
def home():
    with open("TESTING.txt","a") as t:
        t.write(str(request))
        t.write("\n")
    return render_template("/SU/home.html", small_info="vdfd")


@app.route("/New Account", methods=["POST", "GET"])
@app.route("/New Account/", methods=["POST", "GET"])
def new_account():
    if "New Account User Name" in session or "New Account Password" in session:
        # return redirect("/Login")
        if request.method == "POST":
            user_name = request.form["UN"]
            name = request.form["N"]
            password = request.form["P"]
            email = request.form["E"]
            bg_image = request.form["BGI"]
            logo = request.form["L"]
            about_info = request.form["AI"]
            contact_info = request.form["CI"]
            contac_number = request.form["CN"]
            motto = request.form["M"]
            institute_name = request.form["IN"]
            l = [
                name,
                user_name,
                password,
                email,
                about_info,
                contact_info,
                contac_number,
                motto,
                institute_name,
            ]
            if "" in l or None in l:
                flash("Something is missing ! ", "danger")
                return redirect("/New Account")
            else:
                na = New_Account(
                    user_name=user_name,
                    name=name,
                    password=password,
                    bg_image=bg_image,
                    logo=logo,
                    about_info=about_info,
                    contact_info=contact_info,
                    contact_number=contac_number,
                    motto=motto,
                    institute_name=institute_name,
                    email=email,
                )
                check_institute_name_result = na.check_institute_name()
                print(check_institute_name_result)
                if check_institute_name_result is True:
                    pass
                else:
                    flash(
                        "Some one is using the same institute name we are sorry.",
                        "danger",
                    )
                    return render_template(
                        "/SU/new_account.html",
                        user_name=user_name,
                        name=name,
                        password=password,
                        bg_image=bg_image,
                        logo=logo,
                        about_info=about_info,
                        contact_info=contact_info,
                        contact_number=contac_number,
                        motto=motto,
                        institute_name=institute_name,
                        email=email,
                    )
        else:
            return render_template("/SU/new_account.html")
    else:
        if request.method == "POST":
            user_name = request.form["UN"]
            name = request.form["N"]
            password = request.form["P"]
            email = request.form["E"]
            bg_image = request.form["BGI"]
            logo = request.form["L"]
            about_info = request.form["AI"]
            contact_info = request.form["CI"]
            contac_number = request.form["CN"]
            motto = request.form["M"]
            institute_name = request.form["IN"]
            l = [
                name,
                user_name,
                password,
                email,
                about_info,
                contact_info,
                contac_number,
                motto,
                institute_name,
            ]
            if "" in l or None in l:
                flash("Something is missing ! ", "danger")
                return redirect("/New Account")
            else:
                na = New_Account(
                    user_name=user_name,
                    name=name,
                    password=password,
                    bg_image=bg_image,
                    logo=logo,
                    about_info=about_info,
                    contact_info=contact_info,
                    contact_number=contac_number,
                    motto=motto,
                    institute_name=institute_name,
                    email=email,
                )
                check_institute_name_result = na.check_institute_name()
                print(check_institute_name_result)
                results = [
                    na.check_institute_name(),
                    na.check_user_name_and_password(),
                ]
                print(results)
                if False not in results:
                    na.add_to_db()
                    flash("New Account Created ! 👍 ", "success")
                    check_email_result = na.check_email()
                    if check_email_result is True:
                        flash(
                            "Some one is using the same email, change the email address as soon as possible ! ",
                            "danger",
                        )
                    return redirect("/")
                else:
                    p = []
                    if results[0] is False:
                        p.append("Institute Name is already taken ! ")
                        print(results)
                    if results[1] is False:
                        p.append("Some one is using the same user_name and password ! ")
                    print(p)
                    for i in p:
                        flash(i, "danger")
                    p.clear()
                    return render_template(
                        "/SU/new_account.html",
                        user_name=user_name,
                        name=name,
                        password=password,
                        bg_image=bg_image,
                        logo=logo,
                        about_info=about_info,
                        contact_info=contact_info,
                        contact_number=contac_number,
                        motto=motto,
                        institute_name=institute_name,
                        email=email,
                    )
        else:
            return render_template("/SU/new_account.html")


@app.route("/Login")
@app.route("/Login/")
def login():
    if "New Account New Account" in session and "New Account Password" in session:
        l = Login(user_name=session["New Account New Account"], password=session["New Account Password"])
        check_result = l.check()
        if check_result is True:
            info = l.return_info()
            session[f"{info['Institute Name']} User Name"] = user_name
            session[f"{info['Institute Name']} Password"] = password
            session[f"{info['Institute Name']} Info"] = info
            return redirect(f"/IS/Institute/{info['Institute Name']}/Creator")
        else:
            return redirect("/Login")
    elif "Forgot Password User Name" in session and "Forgot Password Password" in session:
        user_name = session["Forgot Password User Name"]
        password = session["Forgot Password Password"]
        l = Login(user_name=user_name, password=password)
        check_result = l.check()
        if check_result is True:
            info = l.return_info()
            session[f"{info['Institute Name']} User Name"] = user_name
            session[f"{info['Institute Name']} Password"] = password
            session[f"{info['Institute Name']} Info"] = info
            return redirect(f"/IS/Institute/{info['Institute Name']}/Creator")

        else:
            return redirect("/Login")
    else:
        if request.method == "POST":
            user_name = request.form["UN"]
            password = request.form["P"]
            l = Login(user_name=user_name, password=password)
            check_result = l.check()
            if check_result is True:
                info = l.return_info()
                session[f"{info['Institute Name']} User Name"] = user_name
                session[f"{info['Institute Name']} Password"] = password
                session[f"{info['Institute Name']} Info"] = info
                return redirect(f"/IS/Institute/{info['Institute Name']}/Creator")
            else:
                flash("User Name or Password is incorrect ! ", "danger")
                return redirect("/Login")
        else:
            return render_template("/SU/login.html")

@app.route("/Forgot Password Login")
def forgot_passwod_login():
    if "Email" in session:
        r = Return()
        result = r.return_user_name_password(email=email)
        session["Forgot Password User Name"] = result["User Name"]
        session["Forgot Password Password"] = result["Password"]
    else:
        return abort(404)
@app.route("/Forgot Password")
@app.route("/Forgot Password/")
def forgot_email():
    if "Email" in session:
        fp = Forgot_Password(email=session["Email"])
        send_email_result = fp.send_email()
    if request.method == "POST":
        email = request.form["E"]
        fp = Forgot_Password(email=email)
        send_email_result = fp.send_email()
        if send_email_result is True:
            flash("We send you a email click the link","success")
            session["Email"] = email
            return render_template("/SU/forgot_password_after.html")
        else:
            flash(f"There is no institute that has the email as {email}","danger")
            return redirect("/Login")
    else:
        return render_template("/SU/forgot_passwod.html")


@app.route("/Ask")
@app.route("/Ask/")
def ask():
    if request.method == "POST":
        topic = request.form["T"]
        problem = request.form["P"]
        email = request.form["E"]
        institute_name = request.form["IN_NAME"]
        name = request.form["N"]
        a = Ask(topic=topic,problem=problem,email=email,institute_name=institute_name,name=name)
        a.add_ask()
        flash("We will try to get back to you as soon as possible.","success")
        return redirect("/")
    else:
        return render_template("/SU/ask.html")


@app.route("/Instructions")
@app.route("/Instructions/")
def instructions():
    return render_template("/SU/instructions.html",instructions="LOL")


@app.route("/Contact")
@app.route("/Contact/")
def contact():
    return render_template("/SU/contact.html",contac_info="LOL",contact_no="LOL")


@app.route("/About")
@app.route("/About/")
def about_main():
    return render_template("/SU/about_main.html", about_info="LOL")


@app.route("/About/About_Type=<string:about_type>")
@app.route("/About/About_Type=<string:about_type>/")
def about_sub(about_type):
    return render_template("/SU/about_IS.html", about_info="LOL")


@app.route("/IS/Search_Institute(s)")
@app.route("/IS/Search_Institute(s)/")
def search_institutes_main():
    if request.method == "POST":
        search = request.form["S"]
        return redirect(f"/IS/Search_Institutes={search}/")
    else:
        return render_template("search_institues.html", institutes=["LOL", "LOL"])


@app.route("/IS/Search_Institutes=<string:institute_name>")
@app.route("/IS/Search_Institutes=<string:institute_name>/")
def search_institutes_sub(institute_name):
    institute_check_result = institute_check(institute_name=institute_name)
    if institute_check_result is True:
        return redirect(f"/IS/Institute/{institute_name}/")
    else:
        flash(f"No institute as {institute_name}", "danger")
        return redirect("/IS/Search_Institute(S)/")


# Institute


@app.route("/IS/Institute/<string:institute_name>/Creator")
@app.route("/IS/Institute/<string:institute_name>/Creator/")
def creator_home(institute_name):
    if (
        f"{institute_name} User Name" in session
        and f"{institute_name} Password" in session
        or f"{institute_name} Info" in session
    ):
        return (
            f"<h1> Creator \n Session Info : {session[f'{institute_name} Info']} </h1>"
        )
    else:
        return abort(404)


@app.route("/IS/Institute_Name=<string:institute_name>")
@app.route("/IS/Institute_Name=<string:institute_name>/")
def institute_home(institute_name):
    return institute_name


# See Info
@app.route("/IS/Programmer")
@app.route("/IS/Programmer/")
def see_infologin():  # Login
    pass


@app.route(
    "/IS/Programmer/Home/<string:programmer_name>"
)  # Programmer Name is encodeed ! (json,pickle)
def see_info_home(programmer_name):
    pass
