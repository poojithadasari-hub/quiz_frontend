import gradio as gr
import requests
import os
API_URL = "https://quiz-backend-qtjy.onrender.com/generate_quiz"


def generate(topic, difficulty, questions):

    payload = {
        "topic": topic,
        "difficulty": difficulty,
        "questions": int(questions)
    }

    response = requests.post(API_URL, json=payload)

    if response.status_code == 200:
        return response.json()["quiz"]

    return "Error generating quiz"


demo = gr.Interface(
    fn=generate,
    inputs=[
        gr.Textbox(label="Topic"),
        gr.Dropdown(
            ["Easy", "Medium", "Hard"],
            label="Difficulty"
        ),
        gr.Slider(1, 20, value=5, step=1,
                  label="Number of Questions")
    ],
    outputs=gr.Textbox(label="Generated Quiz", lines=25),
    title="AI Quiz Generator"
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )