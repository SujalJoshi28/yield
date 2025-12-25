# app.py
import os
import pandas as pd
from flask import Flask, request, render_template, redirect, url_for, session
from werkzeug.utils import secure_filename
from collections import Counter

# Import your simplified NLP function
from models import analyze_sentiment

# --- Flask App Setup ---
app = Flask(__name__)
# A secret key is required to use sessions
app.secret_key = 'your_super_secret_key' # You can change this to a random string

# --- Configuration ---
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# Define constants for easier management
COMMENTS_COLUMN_NAME = 'CommentText'
MAX_COMMENTS_TO_PROCESS = 50 # This controls how many comments are analyzed

def allowed_file(filename):
    """Checks for allowed file extensions."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'csv', 'xlsx'}

# --- App Routes ---

@app.route('/', methods=['GET', 'POST'])
def dashboard():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '' or not allowed_file(file.filename):
            return redirect(request.url)

        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        try:
            df = pd.read_excel(filepath) if filename.endswith('.xlsx') else pd.read_csv(filepath)

            if COMMENTS_COLUMN_NAME not in df.columns:
                return render_template('index.html', error=f"Error: '{COMMENTS_COLUMN_NAME}' column not found.")
            
            df_processed = df[[COMMENTS_COLUMN_NAME]].dropna().head(MAX_COMMENTS_TO_PROCESS)
            df_processed.rename(columns={COMMENTS_COLUMN_NAME: 'comment'}, inplace=True)
            
            comments_for_analysis = df_processed['comment'].tolist()

        except Exception as e:
            return render_template('index.html', error=f"Error processing file: {e}")

        df_processed['sentiment'] = [analyze_sentiment(comment) for comment in comments_for_analysis]
        
        total_comments = len(comments_for_analysis)
        sentiment_counts = Counter(df_processed['sentiment'])
        positive_count = sentiment_counts.get('POSITIVE', 0)
        negative_count = sentiment_counts.get('NEGATIVE', 0)
        
        positive_percentage = round((positive_count / total_comments) * 100, 1) if total_comments > 0 else 0
        negative_percentage = round((negative_count / total_comments) * 100, 1) if total_comments > 0 else 0
        
        chart_data = {'labels': ['Positive', 'Negative'], 'data': [positive_count, negative_count]}

        session['results_ready'] = True
        session['total_comments'] = total_comments
        session['positive_percentage'] = positive_percentage
        session['negative_percentage'] = negative_percentage
        session['chart_data'] = chart_data
        session['comments_data'] = df_processed.to_dict('records')

        return redirect(url_for('dashboard'))

    return render_template('index.html', **session.get_object_vars())

@app.route('/comments')
def comments():
    return render_template('comments.html', **session.get_object_vars())

@app.route('/analytics')
def analytics():
    return render_template('analytics.html', **session.get_object_vars())

@app.route('/export')
def export():
    return render_template('export.html')

if __name__ == '__main__':
    app.run(debug=True)