import pymongo
from pymongo import MongoClient
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders


class Send_Email:
    def __init__(self, email, message, subject):
        self.e = email
        self.s = subject
        self.m = message

    def send_email(self):
        email_user = "go2ranuga@gmail.com"
        email_password = "REMOVED"
        email_send = self.e
        subject = self.s
        msg = MIMEMultipart()
        msg["From"] = email_user
        msg["To"] = email_password
        msg["Subject"] = subject
        body = self.m
        msg.attach(MIMEText(body, "plain"))
        text = msg.as_string()
        try:
            server = smtplib.SMTP_SSL("smtp.gmail.com")
            server.ehlo()
            server.login(email_user, email_password)
            server.sendmail(email_user, email_send, text)
            print(" > Gmail Sended......")
            server.quit()
        except:
            server = smtplib.SMTP_SSL("smtp.gmail.com")
            server.ehlo()
            server.login(email_user, email_password)
            server.sendmail(email_user, email_send, msg.as_string())
            print(" > Email Sended....")
            server.quit()


class New_Account:
    def __init__(
        self,
        user_name,
        name,
        password,
        bg_image,
        logo,
        about_info,
        contact_info,
        contact_number,
        motto,
        institute_name,
        email,
    ):
        self.un = user_name
        self.n = name
        self.p = password
        self.bg_image = bg_image
        self.l = logo
        self.ai = about_info
        self.ci = contact_info
        self.cn = contact_number
        self.m = motto
        self.in_name = institute_name
        self.e = email
        self.cluster = MongoClient(
            "mongodb+srv://Ranuga:REMOVED@cluster.4sp0j.mongodb.net/IMS?retryWrites=true&w=majority"
        )
        self.db = self.cluster["IMS"]
        self.collection = self.db["IMSU"]

    def check_institute_name(self) -> bool:
        global result
        try:
            for result in self.collection.find({"Institute_Name": self.in_name}):
                result = result
            if result == "":
                return True
            else:
                return False
        except:
            return True

    def check_user_name_and_password(self) -> bool:
        try:
            for result in self.collection.find(
                {"User_Name": self.un, "Password": self.p}
            ):
                result = result
            if result is None or result == "":
                return True
            else:
                return False
        except:
            return True

    def check_email(self) -> bool:
        try:
            for result in self.collection.find({"Email": self.e}):
                result = result
            if result is None or result == "":
                return True
            else:
                return False
        except:
            return True

    def add_to_db(self) -> bool:
        try:
            l = []
            for result in self.collection.find({}):
                l.append(result["_id"])
            print(l[-1] + 1)
            i = l[-1] + 1
            post = {
                "_id": i,
                "User_Name": self.un,
                "Email": self.e,
                "Password": self.p,
                "Institute_Name": self.in_name,
                "Bg Image Url": self.bg_image,
                "Logo Url": self.l,
                "About Info": self.ai,
                "Contact Info": self.ci,
                "Contact Number": self.cn,
                "Motto": self.m,
            }
            self.collection.insert_one(post)
            se = Send_Email(
                email=email,
                message="New IS Account Created ! ",
                subject="IS New Account",
            )
            se.send_email()
            return True
        except:
            post = {
                "_id": 0,
                "User_Name": self.un,
                "Email": self.e,
                "Password": self.p,
                "Institute_Name": self.in_name,
                "Bg Image Url": self.bg_image,
                "Logo Url": self.l,
                "About Info": self.ai,
                "Contact Info": self.ci,
                "Contact Number": self.cn,
                "Motto": self.m,
                "Name": self.n,
            }
            with open("A.txt", "w") as a:
                a.write(str(self.in_name))
            with open("A.txt", "r") as a:
                i = a.read()
                print(i)
            db = self.cluster["i"]
            parent_collection = db["Parent"]
            teacher_collection = db["Teacher"]
            student_collection = db["Student"]
            sub_creator_collection = db["Sub Creator"]
            data_entry_collection = db["Data Entry"]
            self.collection.insert_one(post)
            se = Send_Email(
                email=email,
                message="New IS Account Created ! ",
                subject="IS New Account",
            )
            se.send_email()
            return True
        else:
            return False
class Forgot_Password:
    def __init__(self, email):
        self.e = email

    def check(self) -> bool:
        pass

    def send_email(self) -> bool:
        fp = Forgot_Password(email=self.e)
        check_result = fp.check()
        if check_result is True:
            se = Send_Email(email=email,message="Go to the url below ! \n \n http://192.168.1.11/Forgot Password Login")
            se.send_email()
        else:
            return False

class Return:
    def __init__(self):
        self.cluster = MongoClient(
            "mongodb+srv://Ranuga:REMOVED@cluster.4sp0j.mongodb.net/IMS?retryWrites=true&w=majority"
        )

    def return_instructions(self):
        pass

    def return_institute_names(self):
        pass

    def return_user_name_password(self, email):
        for result_ in self.collection.find({"Email":email}):
            self.result = result_
        return self.result
        
    def take_home_page_small_info(self):
        pass


def institute_check(institute_name):
    pass

class Ask:
    def __init__(self, topic, problem, email, institute_name, name):
        self.t = topic
        self.p = problem
        self.e = email
        self.in_name = institute_name
        self.n = name
        self.cluster = MongoClient(
            "mongodb+srv://Ranuga:REMOVED@cluster.4sp0j.mongodb.net/IMS?retryWrites=true&w=majority"
        )
        self.db = self.cluster["IMS"]
        self.collection = self.db["ASK"]
    def add_ask(self):
        post = {"Topic":self.t,"Problem":self.p,"Email":self.e,"Institute Name":self.in_name}
        self.collection.insert_one({post})

class Login:
    def __init__(self, user_name, password):
        self.un = user_name
        self.p = password
        self.cluster = MongoClient(
            "mongodb+srv://Ranuga:REMOVED@cluster.4sp0j.mongodb.net/IMS?retryWrites=true&w=majority"
        )
        self.db = self.cluster["IMS"]
        self.collection = self.db["IMSU"]

    def check(self) -> bool:
        for result_ in self.collection.find({"User Name":self.un,"Password":self.p}):
            self.result  = result_
        if self.result is None or self.result == "":
            return False
        else:
            email = self.result["Email"]
            se = Send_Email(email=email,message="Loged In Successfully ! ",subject="Loged Into IS Account")
            se.send_email()
            return True
    def return_info(self) -> bool:
        return self.result
