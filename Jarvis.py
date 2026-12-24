# import pyttsx3 #pip install pyttsx3
# import speech_recognition as sr #pip install speechRecognition
# import datetime
# import wikipedia #pip install wikipedia
# import webbrowser
# import os
# import pyaudio
# import smtplib
# import sys


# engine = pyttsx3.init('sapi5')
# voices = engine.getProperty('voices')
# # print(voices[0].id)
# engine.setProperty('voice', voices[0].id)



# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()



# def wishMe():
#     hour = int(datetime.datetime.now().hour)
#     if hour>=0 and hour<12:
#         speak("Good Morning!")

#     elif hour>=12 and hour<18:
#         speak("Good Afternoon!")   

#     else:
#         speak("Good Evening!")  

#     speak("tell me how may I help you")       

# def takeCommand():
#     #It takes microphone input from the user and returns string output

#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         r.pause_threshold = 1
#         audio = r.listen(source)

#     try:
#         print("Recognizing...")    
#         query = r.recognize_google(audio, language='en-in')
#         print(f"User said: {query}\n")

#     except Exception as e:
#         # print(e)    
#         print("Say that again please...")  
#         return "None"
#     return query

# def sendEmail(to, content):
#     server = smtplib.SMTP('smtp.gmail.com', 587)
#     server.ehlo()
#     server.starttls()
#     server.login('anypurpose522@gmail.com', 'np687754@gmail.com')
#     server.sendmail('anypyrpose522@gmail.com', to, content)
#     server.close()

# if __name__ == "__main__":
#     wishMe()
#     while True:
#     # if 1:
#         query = takeCommand().lower()

#         # Logic for executing tasks based on query
#         if 'wikipedia' in query:
#             speak('Searching Wikipedia...')
#             query = query.replace("wikipedia", "")
#             results = wikipedia.summary(query, sentences=2)
#             speak("According to Wikipedia")
#             print(results)
#             speak(results)

#         elif 'open youtube' in query:
#             webbrowser.open("youtube.com")

#         elif 'open google' in query:
#             webbrowser.open("google.com")

#         elif 'open stackoverflow' in query:
#             webbrowser.open("stackoverflow.com")
            
#         elif 'ram ram' in query:
#             ram='jai shree raam'
#             speak(ram)  
            
#         elif 'your name'  in query:
#             name= "i am jarvis"
#             speak(name)
        
#         elif 'good' in query:
#             good="my pleasure"
#             speak(good)

#         elif 'yourself' in query:
#             self= 'welll, i am jarvis,  created by my group members by writting codes and because of them i am able to speak and give result to you'
#             speak(self)

            
#         #elif 'hello' or 'hii' in query:
#         #     op= ' how can i help u'
#         #     speak(op) 
            
   
#         elif 'special thanks' in query:
#             thanks= "special thanks to you respected sir, and mam, because of your permission my group member created me."
#             speak(thanks)


#         elif 'play music' in query:
#             music_dir = "C:\songs"
#             songs = os.listdir(music_dir)
#             print(songs)    
#             os.startfile(os.path.join(music_dir, songs[0]))

#         elif 'the time' in query:
#             strTime = datetime.datetime.now().strftime("%H:%M:%S")    
#             speak(f"Sir, the time is {strTime}")

#         # elif 'open code' in query:
#         #     codePath = "C:\\Users\\Haris\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
#         #     os.startfile(codePath)

#         elif 'email to ' in query:
#             try:
#                 speak("What should I say?")
#                 content = takeCommand()
#                 to = "np687754@gmail.com"
#                 sendEmail(to, content)
#                 speak("Email has been sent!")
#             except Exception as e:
#                 print(e)
#                 speak("Sorry my friend. I am not able to send this email")   




# It is a chatgptbased

# import pyttsx3
# import speech_recognition as sr
# import pywhatkit as kit
# import datetime
# import wikipedia
# import os

# # Initialize the pyttsx3 engine for speech
# engine = pyttsx3.init()

# # Set properties for voice speed and volume (optional)
# engine.setProperty('rate', 150)  # Speed of speech
# engine.setProperty('volume', 1)  # Volume level (0.0 to 1.0)

# def speak(text):
#     """Function to speak the text."""
#     engine.say(text)
#     engine.runAndWait()

# def take_command():
#     """Function to listen to voice input and convert it into text."""
#     recognizer = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         recognizer.adjust_for_ambient_noise(source)  # Adjust for noise
#         audio = recognizer.listen(source)
        
#         try:
#             print("Recognizing...")
#             query = recognizer.recognize_google(audio, language="en-in")
#             print(f"You said: {query}")
#             return query.lower()
#         except sr.UnknownValueError:
#             speak("Sorry, I did not understand that. Could you please repeat?")
#             return None
#         except sr.RequestError:
#             speak("Sorry, the service is down. Please try again later.")
#             return None

# def wish_user():
#     """Function to wish the user based on the time of day."""
#     hour = datetime.datetime.now().hour
#     if hour >= 0 and hour < 12:
#         speak("Good Morning!")
#     elif hour >= 12 and hour < 18:
#         speak("Good Afternoon!")
#     else:
#         speak("Good Evening!")
    
#     speak("How can I assist you today?")

# def tell_time():
#     """Function to tell the current time."""
#     current_time = datetime.datetime.now().strftime("%I:%M %p")
#     speak(f"The time is {current_time}")

# def search_wikipedia(query):
#     """Function to search Wikipedia and speak the result."""
#     speak("Searching Wikipedia...")
#     result = wikipedia.summary(query, sentences=2)
#     speak(result)

# def open_website(query):
#     """Function to open a website."""
#     website_name = query.replace("open", "").strip()
#     speak(f"Opening {website_name}...")
#     kit.playonyt(f"open {website_name}")

# def play_music(query):
#     """Function to play music on YouTube."""
#     speak("Playing music on YouTube...")
#     kit.playonyt("music")

# def main():
#     """Main function to drive the assistant."""
#     wish_user()
    
#     while True:
#         query = take_command()
        
#         if query:
#             if "time" in query:
#                 tell_time()
#             elif "wikipedia" in query:
#                 search_wikipedia(query)
#             elif "open" in query:
#                 open_website(query)
#             elif "play music" in query:
#                 play_music(query)
#             elif "exit" in query or "quit" in query:
#                 speak("Goodbye! Have a nice day!")
#                 break
#             else:
#                 speak("Sorry, I can't perform that task yet.")

# if __name__ == "__main__":
#     main()




