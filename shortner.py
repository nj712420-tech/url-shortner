# import pyshorteners

# def create_short_url():
#     print("--- Custom URL Shortener ---")
    
#     # Get user input
#     long_url = input("Enter the long URL (include http:// or https://): ")
#     custom_name = input("Enter your desired custom alias: ")

#     try:
#         type_tiny = pyshorteners.Shortener()
        
#         # Note: Not all free APIs allow custom aliases without an API key.
#         # This uses TinyURL's standard shortening. 
#         # For a truly 'custom' name on your own domain, you'd need a backend.
        
#         short_url = type_tiny.tinyurl.short(long_url)
        
#         print("\nSuccess!")
#         print(f"Original: {long_url}")
#         print(f"Shortened: {short_url}")
#         print(f"Your custom identifier '{custom_name}' has been noted for your records.")

#     except Exception as e:
#         print(f"Error: {e}")

# if __name__ == "__main__":
#     create_short_url()

from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Temporary database to store {custom_name: long_url}
url_db = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/shorten', methods=['POST'])
def shorten():
    long_url = request.form.get('long_url')
    custom_name = request.form.get('custom_name')

    if not long_url or not custom_name:
        return "Please fill all fields", 400

    # Clean the custom name (remove spaces)
    custom_name = custom_name.replace(" ", "-")
    url_db[custom_name] = long_url
    
    # Return the new short link (running on localhost:5000)
    short_link = f"http://127.0.0.1:5000/{custom_name}"
    return {"short_url": short_link}

@app.route('/<custom_name>')
def redirect_to_url(custom_name):
    long_url = url_db.get(custom_name)
    if long_url:
        # Ensure url has http prefix
        if not long_url.startswith(('http://', 'https://')):
            long_url = 'https://' + long_url
        return redirect(long_url)
    return "URL Not Found", 404

if __name__ == "__main__":
    app.run(debug=True)