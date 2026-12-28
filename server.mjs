import express from "express";
import OpenAI from "openai";
import dotenv from "dotenv";

dotenv.config();

const app = express();

app.use(express.json());
app.use(express.static("."));

const client = new OpenAI({
    apiKey: process.env.OPENAI_API_KEY
});

app.post("/api/chat", async (req, res) => {
    try {
        const question = req.body.question;

        if (!question || !question.trim()) {
            return res.status(400).json({
                answer: "Please enter a question."
            });
        }

        const response = await openai.responses.create({
  model: "gpt-4.1-mini",
  instructions: "You are Learnify, a friendly AI learning assistant for school and college students. Answer questions clearly and simply. Explain different subjects in a student-friendly way.",
  input: question
});


        res.json({
            answer: response.output_text
        });

    } catch (error) {
        console.error(error);

        res.status(500).json({
            answer: "Sorry! AI could not respond. Please check your API setup and try again."
        });
    }
});

app.listen(3000, () => {
    console.log("Learnify running at http://localhost:3000");
});
