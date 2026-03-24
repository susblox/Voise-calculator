import pygame
import pyttsx3
import speech_recognition as sr

# Initialize Pygame and Speech
pygame.init()
engine = pyttsx3.init()
r = sr.Recognizer()

# Screen Setup
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Voice Calculator")

# Colors & Fonts
WHITE, BLACK, GRAY = (255, 255, 255), (0, 0, 0), (200, 200, 200)
GREEN = (0, 180, 0)
font = pygame.font.SysFont("Arial", 30)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        # Calibrate for room noise
        r.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            query = r.recognize_google(audio)
            print(f"User said: {query}")
            return query
        except Exception as e:
            print("Could not understand")
            return "Error"

def calculate(expression):
    # Basic cleanup for voice-to-math conversion
    expression = expression.lower().replace('plus', '+').replace('minus', '-').replace('times', '*').replace('divided by', '/')
    try:
        # eval is okay for a simple local project, but be careful with it!
        return str(eval(expression))
    except:
        return "Calculation Error"

# --- Main Loop ---
running = True
display_text = "Press 'L' to Speak"
result_text = ""

while running:
    screen.fill(WHITE)
    
    # Render Text
    instructions = font.render(display_text, True, BLACK)
    result_display = font.render(result_text, True, GREEN)
    screen.blit(instructions, (50, 200))
    screen.blit(result_display, (50, 300))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_l: # Press 'L' to trigger voice
                display_text = "Listening..."
                pygame.display.flip() # Update screen to show "Listening"
                
                voice_input = listen()
                if voice_input != "Error":
                    result_text = calculate(voice_input)
                    display_text = f"You said: {voice_input}"
                    speak(f"The answer is {result_text}")
                else:
                    display_text = "Try again (Press L)"

    pygame.display.flip()

pygame.quit()