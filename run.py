from app import create_app

app = create_app()

if __name__ == "__main__":
    print("Starting Text Normalization App on http://localhost:8000")
    app.run(debug=True, port=8000)
