#import required modules
import os
import datetime
import pyttsx3
import speech_recognition as sr
import webbrowser
import wikipedia

#create engine for text to speech
engine= pyttsx3.init()
engine.setProperty("rate",90)

#speak function 
def speak(text):
    print("assistant:" ,text)
    engine.say(text)
    engine.runAndWait()



#command taking function
def take_command():
    listener=sr.Recognizer()
    with sr.Microphone() as sourse:
        print("Listening....Cheppu ..Vintunna")
        audio = listener.listen(sourse)
        try:
            command = listener.recognize_google(audio)#audio to text
            command= command.lower()
            print("you said :",command)
            return command
        except:
            return "" 
#create run assistant function
def run_assistant():
    command = take_command()

    # in command it have  time word
    if "time" in command:
        time=datetime.datetime.now().strftime("%I:%M:%p")
        speak(f"the current time{time}")

     #date in command,it returns the current dte
    elif  "date" in command:
        date=datetime.today()
        speak(f"today date is {date}")
        #open notepad
    elif "open notepad " in command:
        speak ("opening notepad")
        os.system("notepad")
    elif "open youtube" in command:
        speak("opening youtube")
        webbrowser.open("https://www.youtube.com/")
    elif  "hey siri" in command:
        query=command.replace("hey siri","")
        if query:
            
            url=f"https://www.google.com/search?q={query}"
            speak(f"looking for {query}")
            webbrowser.open(url)
    elif "tell me about" in command or "who is" in command or "what is" in command:
        try:
            topic = command.replace("tell me about", "").replace("who is", "").replace("what is", "").strip()
            if topic:
                info = wikipedia.summary(topic, sentences=2)
                speak(info)
            else:
                speak("Please say the topic again.")
        except Exception:
            speak("Sorry, I could not find information about that.")
  
    elif "bye" in command or "stop" in command:
        speak("UNTA ikaa byee")
        exit()
    else:
        speak("Nenu unna ga mawa don't worry , Nannu adugu chepthanuuu like open yputube,open notepad,time or date")
   
            
          
          
          
          


        #main function
if __name__=="__main__":
    speak("hey mama ,Nenu unna ga mawa don't worry , Nannu adugu chepthanuuu like open yputube,open notepad,time or date") 
    while True:
        run_assistant()
  