from flask import Flask, render_template, request, redirect, jsonify
import os
from supabase import create_client

app = Flask(__name__, template_folder='../templates')

# You get these from your Supabase Project Settings
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase = create_client(url, key)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/shorten', methods=['POST'])
def shorten():
    long_url = request.form.get('long_url')
    custom_name = request.form.get('custom_name').replace(" ", "-")

    # Save to Supabase table named 'links'
    data, count = supabase.table("links").insert({
        "short_id": custom_name, 
        "original_url": long_url
    }).execute()

    # Change this to your Vercel URL once deployed
    short_link = f"{request.host_url}{custom_name}"
    return jsonify({"short_url": short_link})

@app.route('/<custom_name>')
def redirect_to_url(custom_name):
    # Search database for the long URL
    response = supabase.table("links").select("original_url").eq("short_id", custom_name).execute()
    
    if response.data:
        return redirect(response.data[0]['original_url'])
    return "URL Not Found", 404