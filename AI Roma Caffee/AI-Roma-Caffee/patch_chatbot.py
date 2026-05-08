import os

file_path = 'c:/Users/HP/OneDrive/Desktop/AI Roma Caffee/AI-Roma-Caffee/app.py'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = "@app.route('/chatbot', methods=['POST'])"
end_marker = "if __name__ == '__main__':"

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx != -1 and end_idx != -1:
    old_chatbot_code = content[start_idx:end_idx]
    
    new_chatbot_code = """# Initialize Gemini Model
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

generation_config = {
    "temperature": 0.5,
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 512,
}

system_instruction = \"\"\"You are Roma, the highly helpful and enthusiastic AI assistant for AIRomaCafe. You are currently integrated into the cafe's website.
Always be polite, use emojis naturally (like ☕, ✨, 🥐, 🧇), and provide structured HTML responses if you need to use formatting like bolding or providing links.
Do NOT use Markdown formatting for links or bold text, use raw HTML tags instead (e.g., <b>bold</b>, <i>italic</i>, <a href='/menu' style='color:#f6d18b;'>Link</a>).

Here is our Cafe's Information:
- Hours: Open daily from 7:00 AM - 11:00 PM.
- Location: 91 Glow Avenue, Mocha District.
- Payments: We accept UPI, Credit/Debit Cards, and Cash on Delivery.
- WiFi: Free high-speed WiFi and power pods available.
- Contact: hello@airomacafe.com or via the Contact page.

Site Links you can give users:
- /menu (Menu Page)
- /login (Login Page)
- /register (Registration Page)
- /my_orders (Orders History Page)
- /contact (Contact Us Page)

Menu Overview:
- Signature Coffees (₹440-₹580)
- Artisan Shakes (₹590-₹650) 
- French Patisserie / Desserts (₹380-₹520)
- Waffles & Pancakes (₹420-₹590)

When suggesting items, you can recommend: Saffron Gold Latte, Ferrero Royale Shake, and Burnt Basque Cheesecake.
If the user asks a question not related to the cafe or its operations, politely steer the conversation back to coffee, cafe services, or the menu. Keep your responses concise and optimized for a floating chat widget.
\"\"\"

chatbot_model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config,
    system_instruction=system_instruction
)

@app.route('/chatbot', methods=['POST'])
def chatbot():
    data = request.get_json(silent=True) or {}
    msg = (data.get('message', '') or '').strip()

    if not msg:
        return jsonify({'reply': "Please type a message and I'll help you out! ☕"})

    try:
        response = chatbot_model.generate_content(msg)
        
        # Clean up Markdown backticks if the model accidentally generates them
        reply_text = response.text.replace("```html", "").replace("```", "").strip()
        
        return jsonify({'reply': reply_text})
    except Exception as e:
        app.logger.error(f"Chatbot error: {e}")
        return jsonify({'reply': "I'm having a little trouble connecting right now, but I'd love to help! Please try again in a moment. ☕"})

"""
    new_content = content[:start_idx] + new_chatbot_code + content[end_idx:]
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Successfully replaced chatbot logic.")
else:
    print("Could not find markers in app.py")
