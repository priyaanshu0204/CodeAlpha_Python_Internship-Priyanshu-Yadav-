# TASK 4: Basic Chatbot — "Cupcake" 🧁
# CodeAlpha Python Internship

import math
import random
import datetime


def extract_math_expression(text):
    """
    Cleans the user's message and extracts just the math part.
    Handles phrases like 'what is 5+5?', 'calculate 10*3', 'solve 9/3' etc.
    """
    # Remove common phrases people say before math
    remove_phrases = [
        "what's", "whats", "what is", "calculate", "solve", "compute",
        "how much is", "can you solve", "can you calculate", "tell me",
        "find", "evaluate", "answer", "result of", "value of", "equals",
        "equal to", "what does", "give me"
    ]
    cleaned = text.lower().strip()
    for phrase in remove_phrases:
        cleaned = cleaned.replace(phrase, "")

    # Remove punctuation except math symbols
    allowed_chars = set("0123456789+-*/%^().abcdefghijklmnopqrstuvwxyz_ ")
    cleaned = "".join(c for c in cleaned if c in allowed_chars).strip()

    # Replace common word operators
    cleaned = (cleaned
               .replace("x", "*")
               .replace("^", "**")
               .replace("÷", "/")
               .replace("×", "*")
               .replace("squared", "**2")
               .replace("cubed", "**3")
               .replace("modulo", "%")
               .replace("mod", "%"))

    return cleaned.strip()


def solve_math(expression):
    """Safely evaluate a cleaned math expression."""
    try:
        allowed = {
            "sqrt": math.sqrt,
            "pow": math.pow,
            "abs": abs,
            "pi": math.pi,
            "e": math.e,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log,
            "log10": math.log10,
            "log2": math.log2,
            "ceil": math.ceil,
            "floor": math.floor,
            "round": round,
            "factorial": math.factorial,
        }
        result = eval(expression, {"__builtins__": {}}, allowed)

        # Format nicely: hide decimals if whole number
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return f"🔢 The answer is: **{result}**"
    except ZeroDivisionError:
        return "⚠️ Oops! You can't divide by zero, silly! 😄"
    except Exception:
        return (
            "⚠️ I couldn't solve that expression.\n"
            "   Try something like: '12 * 3', '100 / 4', 'sqrt(81)', '2 ** 8'\n"
            "   Or say 'math help' to see all supported operations! 🧁"
        )


def is_math_expression(text):
    """
    Smarter check — detects math even inside sentences like 'what's 5+5?'
    """
    math_keywords = ["sqrt", "pow", "abs", "sin", "cos", "tan", "log",
                     "ceil", "floor", "factorial", "pi", "calculate",
                     "solve", "compute", "what is", "what's", "how much"]
    math_operators = set("+-*/^%")

    tl = text.lower()

    has_keyword = any(kw in tl for kw in math_keywords)
    has_digit = any(c.isdigit() for c in tl)
    has_operator = any(c in math_operators for c in tl)

    return has_digit and (has_operator or has_keyword)



fun_facts = [
    "Honey never spoils — archaeologists found 3000-year-old honey in Egyptian tombs! 🍯",
    "A group of flamingos is called a 'flamboyance'. How fabulous! 🦩",
    "Bananas are slightly radioactive — but totally safe to eat! 🍌",
    "Octopuses have three hearts and blue blood! 🐙",
    "The Eiffel Tower grows about 15 cm taller in summer due to heat expansion! 🗼",
    "A day on Venus is longer than a year on Venus. Space is wild! 🪐",
    "Cows have best friends and get stressed when separated from them. 🐄",
    "The word 'Python' in programming was inspired by Monty Python! 🐍",
    "Your brain generates enough electricity to power a small light bulb! 💡",
    "A snail can sleep for 3 years. Respect the nap! 🐌",
    "Hot water freezes faster than cold water. It's called the Mpemba effect! ❄️",
    "There are more stars in the universe than grains of sand on Earth. 🌟",
]

jokes = [
    ("Why do programmers prefer dark mode?", "Because light attracts bugs! 🐛😂"),
    ("Why was the math book sad?", "Because it had too many problems! 📚😂"),
    ("What do you call a bear with no teeth?", "A gummy bear! 🐻😂"),
    ("Why can't you give Elsa a balloon?", "Because she'll let it go! 🎈😂"),
    ("What do you call a fake noodle?", "An impasta! 🍝😂"),
    ("Why did the scarecrow win an award?", "Because he was outstanding in his field! 🌾😂"),
    ("What do you call cheese that isn't yours?", "Nacho cheese! 🧀😂"),
    ("Why did the bicycle fall over?", "Because it was two-tired! 🚲😂"),
    ("What's a computer's favourite snack?", "Microchips! 💻😂"),
    ("Why did the student eat his homework?", "Because the teacher told him it was a piece of cake! 🎂😂"),
]

compliments = [
    "You're doing amazing and I'm so proud of you! 💖",
    "You're literally the smartest person I know. Keep going! 🌟",
    "You're braver than you believe and smarter than you think! 🦋",
    "Just so you know — you're absolutely crushing it today! 🔥",
    "You're a whole vibe and the world is better with you in it! ✨",
    "You're like a cupcake — sweet, unique, and wonderful! 🧁",
    "Everything you do matters. Keep shining! ☀️",
    "You've got this. I believe in you 100%! 💪",
]

motivational_quotes = [
    '"The secret of getting ahead is getting started." — Mark Twain 🚀',
    '"It always seems impossible until it\'s done." — Nelson Mandela 💪',
    '"Believe you can and you\'re halfway there." — Theodore Roosevelt 🌟',
    '"Don\'t watch the clock; do what it does. Keep going." — Sam Levenson ⏰',
    '"Dream big and dare to fail." — Norman Vaughan 🦅',
    '"You are never too old to set another goal or dream a new dream." — C.S. Lewis 🌈',
    '"Push yourself, because no one else is going to do it for you." 🔥',
]


def play_guessing_game():
    """Mini number guessing game."""
    secret = random.randint(1, 10)
    print("\n🎮 Let's play! I'm thinking of a number between 1 and 10.")
    print("   You have 4 attempts. Good luck! 🍀\n")
    attempts = 4

    for i in range(attempts):
        try:
            guess = int(input(f"   Guess #{i+1}: "))
        except ValueError:
            print("   ⚠️ Please enter a whole number!")
            continue

        if guess == secret:
            return f"🎉 YES! You got it in {i+1} attempt(s)! The number was {secret}! You're amazing! 🌟"
        elif guess < secret:
            remaining = attempts - i - 1
            print(f"   📈 Too low! Try higher. ({remaining} guess(es) left)")
        else:
            remaining = attempts - i - 1
            print(f"   📉 Too high! Try lower. ({remaining} guess(es) left)")

    return f"😢 Aww! You ran out of guesses. The number was {secret}. Want to try again? 🧁"


def play_word_scramble():
    """Mini word scramble game."""
    words = [
        ("python", "a popular programming language 🐍"),
        ("laptop", "a portable computer 💻"),
        ("coding", "writing programs 💡"),
        ("galaxy", "a system of stars 🌌"),
        ("puzzle", "a fun brain game 🧩"),
    ]
    word, hint = random.choice(words)
    scrambled = list(word)
    random.shuffle(scrambled)
    scrambled_word = "".join(scrambled)

    print(f"\n🔤 WORD SCRAMBLE!")
    print(f"   Hint: {hint}")
    print(f"   Scrambled: {scrambled_word.upper()}")

    for attempt in range(3):
        guess = input(f"   Your answer (attempt {attempt+1}/3): ").strip().lower()
        if guess == word:
            return f"🎉 Correct! The word was '{word.upper()}'! You're so smart! 🌟"
        else:
            print(f"   ❌ Nope! Try again.")

    return f"😅 The word was '{word.upper()}'! Better luck next time! 🧁"


def trivia_question():
    """Ask a random trivia question."""
    questions = [
        {
            "q": "What is the capital of France?",
            "options": ["A) London", "B) Berlin", "C) Paris", "D) Rome"],
            "answer": "c",
            "fun": "Paris has been the capital since 987 AD! 🗼"
        },
        {
            "q": "How many planets are in our solar system?",
            "options": ["A) 7", "B) 8", "C) 9", "D) 10"],
            "answer": "b",
            "fun": "Pluto was reclassified as a dwarf planet in 2006! 🪐"
        },
        {
            "q": "What language is used to style web pages?",
            "options": ["A) HTML", "B) Python", "C) CSS", "D) Java"],
            "answer": "c",
            "fun": "CSS stands for Cascading Style Sheets! 🎨"
        },
        {
            "q": "What is 2 to the power of 10?",
            "options": ["A) 512", "B) 256", "C) 2048", "D) 1024"],
            "answer": "d",
            "fun": "2^10 = 1024, which is why 1KB = 1024 bytes! 💻"
        },
        {
            "q": "Which planet is the largest in our solar system?",
            "options": ["A) Saturn", "B) Neptune", "C) Jupiter", "D) Uranus"],
            "answer": "c",
            "fun": "Jupiter is so big, all other planets could fit inside it! 🌍"
        },
    ]
    q = random.choice(questions)
    print(f"\n🧠 TRIVIA TIME!")
    print(f"   {q['q']}")
    for opt in q["options"]:
        print(f"   {opt}")

    answer = input("   Your answer (A/B/C/D): ").strip().lower()

    if answer == q["answer"]:
        return f"✅ Correct! 🎉 Fun fact: {q['fun']}"
    else:
        correct_letter = q["answer"].upper()
        correct_text = q["options"][ord(q["answer"]) - ord("a")]
        return f"❌ Not quite! The answer was {correct_letter}) {correct_text.split(') ')[1]}. Fun fact: {q['fun']}"



def unit_converter():
    """Simple unit conversion menu."""
    print("\n📐 UNIT CONVERTER — What would you like to convert?")
    print("   1) Celsius ↔ Fahrenheit")
    print("   2) Kilometers ↔ Miles")
    print("   3) Kilograms ↔ Pounds")

    choice = input("   Pick 1, 2, or 3: ").strip()

    try:
        if choice == "1":
            direction = input("   Convert C to F, or F to C? (type 'ctof' or 'ftoc'): ").strip().lower()
            val = float(input("   Enter value: "))
            if direction == "ctof":
                result = (val * 9/5) + 32
                return f"🌡️ {val}°C = {result:.2f}°F"
            else:
                result = (val - 32) * 5/9
                return f"🌡️ {val}°F = {result:.2f}°C"

        elif choice == "2":
            direction = input("   Convert KM to Miles, or Miles to KM? (type 'kmtomi' or 'mitokm'): ").strip().lower()
            val = float(input("   Enter value: "))
            if direction == "kmtomi":
                result = val * 0.621371
                return f"🛣️ {val} km = {result:.2f} miles"
            else:
                result = val * 1.60934
                return f"🛣️ {val} miles = {result:.2f} km"

        elif choice == "3":
            direction = input("   Convert KG to Pounds, or Pounds to KG? (type 'kgtolb' or 'lbtokg'): ").strip().lower()
            val = float(input("   Enter value: "))
            if direction == "kgtolb":
                result = val * 2.20462
                return f"⚖️ {val} kg = {result:.2f} lbs"
            else:
                result = val / 2.20462
                return f"⚖️ {val} lbs = {result:.2f} kg"
        else:
            return "⚠️ Please pick 1, 2, or 3!"

    except ValueError:
        return "⚠️ Please enter a valid number for conversion!"



def get_response(user_input):
    """Returns Cupcake's reply based on user input."""

    raw = user_input.strip()
    text = raw.lower()

    # ── Greetings ──
    if text in ["hello", "hi", "hey", "hii", "helo", "sup", "yo", "howdy"]:
        greetings = [
            "Hey hey! 🧁 So sweet of you to say hi~ What's up?",
            "Hellooo! 🌸 Cupcake is here! How can I sweeten your day?",
            "Hiiii! 🎀 You came to the right place. What do you need?",
        ]
        return random.choice(greetings)

    # ── How are you ──
    elif any(p in text for p in ["how are you", "how r you", "hows you", "you good", "you okay", "you alright"]):
        return "I'm as sweet as ever, thanks for asking! 🧁 How about YOU? 😊"

    # ── Name ──
    elif any(p in text for p in ["your name", "who are you", "what are you called", "introduce yourself"]):
        return (
            "I'm Cupcake! 🧁\n"
            "   Your sweet, smart, and slightly sassy AI bestie.\n"
            "   I can chat, solve math, tell jokes, play games, and so much more!\n"
            "   Type 'help' to see everything I can do~ 💕"
        )

    # ── Age ──
    elif any(p in text for p in ["how old", "your age", "when were you born"]):
        return "Age is just a number, darling~ But I was freshly baked just for YOU! 🧁✨"

    # ── Help / Features ──
    elif any(p in text for p in ["help", "what can you do", "features", "commands", "menu"]):
        return (
            "Here's everything I can do! 🧁✨\n\n"
            "  💬 CHAT\n"
            "     • Greetings, feelings, small talk\n\n"
            "  🔢 MATH\n"
            "     • Type any equation: '5+5', 'what is 10*3?', 'sqrt(81)'\n"
            "     • Say 'math help' for all supported operations\n\n"
            "  🎮 GAMES\n"
            "     • 'guess a number' — number guessing game\n"
            "     • 'word scramble'  — unscramble a word\n"
            "     • 'trivia'         — answer a trivia question\n\n"
            "  📐 TOOLS\n"
            "     • 'convert units' — temperature, distance, weight\n"
            "     • 'flip a coin'   — heads or tails\n"
            "     • 'roll a dice'   — get a number 1–6\n\n"
            "  🌟 FUN\n"
            "     • 'tell me a joke'  — I'll make you laugh!\n"
            "     • 'fun fact'        — random interesting fact\n"
            "     • 'motivate me'     — inspirational quote\n"
            "     • 'compliment me'   — feel good time 💖\n\n"
            "  ⏰ INFO\n"
            "     • 'what time is it' — current time\n"
            "     • 'what day is it'  — today's date\n\n"
            "  👋 Say 'bye' to exit!"
        )

    elif text in ["math help", "math commands", "what math can you do"]:
        return (
            "🔢 Here's the math I can solve!\n\n"
            "  Basic:      5 + 3,  10 - 4,  6 * 7,  100 / 4\n"
            "  Power:      2 ** 8  or  2^8  (= 256)\n"
            "  Remainder:  10 % 3  (= 1)\n"
            "  Square root: sqrt(144)  (= 12)\n"
            "  Absolute:   abs(-50)  (= 50)\n"
            "  Rounding:   round(3.7)  (= 4)\n"
            "  Factorial:  factorial(5)  (= 120)\n"
            "  Constants:  pi,  e\n"
            "  Trig:       sin(pi),  cos(0),  tan(pi/4)\n"
            "  Log:        log(100, 10),  log2(8),  log10(1000)\n\n"
            "  You can also say: 'what is 5+5?' or 'calculate 10*3' 😊"
        )

    elif is_math_expression(text):
        expression = extract_math_expression(text)
        if expression:
            return solve_math(expression)
        else:
            return "⚠️ Hmm, I couldn't find a math expression there. Try '5+5' or 'sqrt(16)'!"

    # ── Jokes ──
    elif any(p in text for p in ["joke", "funny", "make me laugh", "tell me something funny", "make me smile"]):
        setup, punchline = random.choice(jokes)
        return f"😂 {setup}\n   👉 {punchline}"

    # ── Fun facts ──
    elif any(p in text for p in ["fun fact", "fact", "tell me something", "did you know", "random fact"]):
        return f"🌟 Did you know?\n   {random.choice(fun_facts)}"

    # ── Motivational quotes ──
    elif any(p in text for p in ["motivate me", "motivation", "inspire me", "quote", "quotes"]):
        return f"💪 Here's some motivation for you!\n   {random.choice(motivational_quotes)}"

    # ── Compliments ──
    elif any(p in text for p in ["compliment me", "say something nice", "encourage me", "hype me"]):
        return f"💖 {random.choice(compliments)}"

    # ── Time ──
    elif any(p in text for p in ["what time", "current time", "time is it", "time now"]):
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"⏰ The current time is: {now}"

    # ── Date ──
    elif any(p in text for p in ["what date", "today's date", "what day", "day is it", "date today"]):
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return f"📅 Today is: {today}"

    # ── Coin flip ──
    elif any(p in text for p in ["flip a coin", "coin flip", "heads or tails", "flip coin"]):
        result = random.choice(["Heads 🪙", "Tails 🪙"])
        return f"I flipped a coin and got... {result}!"

    # ── Dice roll ──
    elif any(p in text for p in ["roll a dice", "roll dice", "roll the dice", "dice"]):
        result = random.randint(1, 6)
        emojis = ["", "1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣"]
        return f"🎲 You rolled a {emojis[result]} ({result})!"

    # ── Games ──
    elif any(p in text for p in ["guess a number", "number game", "guessing game", "number guessing"]):
        return play_guessing_game()

    elif any(p in text for p in ["word scramble", "scramble", "unscramble"]):
        return play_word_scramble()

    elif any(p in text for p in ["trivia", "quiz", "question me", "test me"]):
        return trivia_question()

    # ── Unit Converter ──
    elif any(p in text for p in ["convert", "unit", "temperature", "celsius", "fahrenheit", "km to miles", "kg to"]):
        return unit_converter()

    # ── Feeling sad / bad ──
    elif any(p in text for p in ["i'm sad", "i feel bad", "i'm tired", "i'm stressed", "feeling down",
                                  "i feel sad", "im sad", "im tired", "im stressed"]):
        return (
            "Aww no! 🥺 I'm here for you, bestie.\n"
            "   You're doing your best and that's more than enough. 💖\n"
            "   Want a joke, a compliment, or some motivation to cheer you up?"
        )

    # ── Feeling happy ──
    elif any(p in text for p in ["i'm happy", "i feel great", "i'm good", "i'm excited", "im happy",
                                  "im good", "im great", "feeling good"]):
        return "Yay!! That makes me happy too! 🎉🧁 Keep that amazing energy going bestie! 💕"

    # ── Love/like Cupcake ──
    elif any(p in text for p in ["i love you", "you're the best", "you are the best", "i like you"]):
        return "Awww! 🧁💖 I love you too, bestie! You made my day! 🌸"

    # ── Bored ──
    elif any(p in text for p in ["i'm bored", "im bored", "i am bored", "bored"]):
        return (
            "No more boredom! 🧁 Here's what we can do:\n"
            "   🎮 Play a game  — say 'guess a number', 'word scramble', or 'trivia'\n"
            "   😂 Laugh a bit  — say 'tell me a joke'\n"
            "   🌟 Learn stuff  — say 'fun fact'\n"
            "   💪 Get hyped   — say 'motivate me'\n"
            "   Pick one! 🎀"
        )

    # ── Thanks ──
    elif any(p in text for p in ["thanks", "thank you", "thx", "ty", "appreciate", "thank u"]):
        return "Aww you're so welcome, bestie! 🧁💕 Anything else I can help with?"

    # ── Goodbye ──
    elif any(p in text for p in ["bye", "goodbye", "see you", "exit", "quit", "cya", "tata", "see ya", "good night", "goodnight"]):
        farewells = [
            "Byeee! 🧁💕 Come back soon, I'll miss you!",
            "See ya later! Stay sweet! 🌸",
            "Goodbye bestie! You're amazing, don't forget it! ✨",
        ]
        return random.choice(farewells)

    # ── Default ──
    else:
        defaults = [
            "Hmm, I'm not quite sure what you mean! 🤔 Try typing 'help' to see what I can do! 🧁",
            "I didn't catch that, bestie! 😅 Say 'help' and I'll show you all my tricks! 🧁",
            "Oops, that one went over my head! 🌸 Type 'help' to see what I understand!",
        ]
        return random.choice(defaults)



def run_cupcake():
    """Main function to run Cupcake chatbot."""

    print("\n" + "🧁" * 22)
    print("       Hi! I'm CUPCAKE 🧁")
    print("    Your sweet & smart AI bestie!")
    print("    Type 'help' to see what I can do.")
    print("    Type 'bye' to exit. 💕")
    print("🧁" * 22 + "\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nCupcake: Byeee! 🧁💕 Take care!")
            break

        if not user_input:
            print("Cupcake: Don't be shy! Say something~ 🧁\n")
            continue

        response = get_response(user_input)
        print(f"Cupcake: {response}\n")

        # Exit condition
        if any(p in user_input.lower() for p in ["bye", "goodbye", "exit", "quit", "cya", "tata", "see you", "see ya", "good night", "goodnight"]):
            break


# Run Cupcake
if __name__ == "__main__":
    run_cupcake()
