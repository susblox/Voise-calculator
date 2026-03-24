import pygame
import pyttsx3
import speech_recognition as sr

# INIT
pygame.init()
engine = pyttsx3.init()
r = sr.Recognizer()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Voice Calculator")

WHITE, BLACK, GRAY = (255, 255, 255), (0, 0, 0), (200, 200, 200)
ORANGE, GREEN = (255, 165, 0), (0, 180, 0)

font = pygame.font.SysFont(None, 50)
small_font = pygame.font.SysFont(None, 30)

display_val = ""

buttons = [
    ('C', 20, 150, 80, 80), ('/', 110, 150, 80, 80), ('*', 200, 150, 80, 80), ('Del', 290, 150, 90, 80),
    ('7', 20, 240, 80, 80), ('8', 110, 240, 80, 80), ('9', 200, 240, 80, 80), ('-', 290, 240, 90, 80),
    ('4', 20, 330, 80, 80), ('5', 110, 330, 80, 80), ('6', 200, 330, 80, 80), ('+', 290, 330, 90, 80),
    ('1', 20, 420, 80, 80), ('2', 110, 420, 80, 80), ('3', 200, 420, 80, 80), ('=', 290, 420, 90, 170),
    ('0', 20, 510, 170, 80), ('.', 200, 510, 80, 80),
]

voice_btn = ('VOICE', 20, 90, 360, 50)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            # Short timeout so the app doesn't hang too long
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

            text = r.recognize_google(audio).lower()
            print("Heard:", text)

            word_to_num = {
                "zero":"0","one":"1","two":"2","three":"3","four":"4",
                "five":"5","six":"6","seven":"7","eight":"8","nine":"9"
            }

            replacements = {
                "plus":"+", "minus":"-", "times":"*", 
                "multiplied by":"*", "into":"*", "divided by":"/"
            }

            # Replace operators
            for word, sym in replacements.items():
                text = text.replace(word, f" {sym} ")

            # Build clean result
            result = ""
            for word in text.split():
                if word in word_to_num:
                    result += word_to_num[word]
                elif word.isdigit(): # <--- ADDED: Keep actual digits like '10'
                    result += word
                elif any(char in "+-*/" for char in word): # Keep operators
                    result += word
            
            return result
    except Exception as e:
        print("Voice Error:", e)
        return ""

def draw_ui():
    screen.fill(WHITE)

    # Display area
    pygame.draw.rect(screen, GRAY, (20, 20, 360, 60))
    # Show last 15 chars so it doesn't run off screen
    txt = font.render(display_val[-15:], True, BLACK)
    screen.blit(txt, (30, 30))

    # Voice button
    pygame.draw.rect(screen, GREEN, voice_btn[1:])
    v_txt = small_font.render("TAP FOR VOICE", True, WHITE)
    screen.blit(v_txt, (120, 105))

    # Calculator grid
    for label, x, y, w, h in buttons:
        color = ORANGE if label in ['=', '+', '-', '*', '/', 'C', 'Del'] else GRAY
        pygame.draw.rect(screen, color, (x, y, w, h))
        btn_txt = font.render(label, True, BLACK)
        # Center the text slightly better
        screen.blit(btn_txt, (x + (w//2 - 15), y + (h//2 - 15)))

# MAIN LOOP
running = True
while running:
    draw_ui()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()

            # Voice Button Click
            vx, vy, vw, vh = voice_btn[1:]
            if vx < mx < vx+vw and vy < my < vy+vh:
                # Give visual feedback that it's listening
                pygame.draw.rect(screen, ORANGE, voice_btn[1:])
                pygame.display.flip()
                
                voice_input = listen()
                display_val += voice_input

            # Grid Buttons Click
            for label, x, y, w, h in buttons:
                if x < mx < x+w and y < my < y+h:
                    if label == 'C':
                        display_val = ""
                    elif label == 'Del':
                        display_val = display_val[:-1]
                    elif label == '=':
                        try:
                            # Safely handle the calculation
                            res = str(eval(display_val))
                            speak(f"The answer is {res}")
                            display_val = res
                        except:
                            display_val = "Error"
                    else:
                        display_val += label

    pygame.display.flip()

pygame.quit()