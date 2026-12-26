from routes import *


@app.before_request
def force_https():
    if request.endpoint in app.view_functions and not request.is_secure:
        return redirect(request.url.replace("http://", "https://"))


if __name__ == "__main__":
    app.run(host="", port=5555)
