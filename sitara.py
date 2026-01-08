# importing speech recognition package from google api
import operator
import speech_recognition as sr
import playsound # to play saved mp3 file
from gtts import gTTS # google text to speech
import os # to save/open files
#from selenium import webdriver # to control browser operations
import pyjokes
import datetime
import time
import webbrowser
num = 1
# Driver Code

		
def assistant_speaks(output):
	global num

	# num to rename every audio file
	# with different name to remove ambiguity
	num += 1
	print("Sitara : ", output)

	toSpeak = gTTS(text = output, lang ='en', slow = False)
	# saving the audio file given by google text to speech
	file = str(num)+".mp3"
	toSpeak.save(file)
	
	# playsound package is used to play the same file.
	playsound.playsound(file, True)
	os.remove(file)



def get_audio():

	rObject = sr.Recognizer()
	audio = ''

	with sr.Microphone() as source:
		print("Speak...")
		
		# recording the audio using speech recognition
		audio = rObject.listen(source, phrase_time_limit = 5)
	print("Stop.") # limit 5 secs
	try:
		text = rObject.recognize_google(audio, language ='en-US')
		print("You : ", text)
		print()
		return text

	except:

		assistant_speaks("Could not understand your audio, PLease try again !")
		return 0
	
def get_audioJokes():

	rObject = sr.Recognizer()
	audio = ''

	with sr.Microphone() as source:
		print("Speak...")
		
		# recording the audio using speech recognition
		audio = rObject.listen(source, phrase_time_limit = 5)
	print("Stop.") # limit 5 secs
	try:
		text = rObject.recognize_google(audio, language ='en-US')
		print("You : ", text)
		print()
		return text

	except:
		while(1):
			assistant_speaks("What can i do for you?")
			text = get_audio()
			if "exit" in str(text) or "bye" in str(text) or "sleep" in str(text):
				assistant_speaks("Ok bye, "+ name+'. I enjoyed talking with you.Humans are interesting by the way')
				break
			if text == 0:
				continue
			procesText(text)

def procesText(input):
	try:					
		input1=input.lower()
		if 'search' in input1 or 'play' in input1 or 'google' in input1:
			# a basic web crawler using selenium
			search_web(input1)
			return

		elif "who are you" in input or "define yourself" in input:
			speak = "Hello, I am Sitara.Your personal Assistant.I am here to make your life easier.You can command me to perform.various tasks such as calculating sums or opening applications etcetra"
			assistant_speaks(speak)
			return
		
		elif "today's date" in input or "current date" in input:
			currentDate=datetime.datetime.now()
			lst=[]
			lst=[currentDate.day,'/',currentDate.month,'/',currentDate.year]
			date=" ".join([str(a) for a in lst ])
			speak="Today's Date: "+ date
			assistant_speaks(speak)
			return
		
		elif "current time" in input or "today's time" in input:
			currentTime=str(time.strftime("%H:%M:%S",time.localtime()))
			speak="Current time is: "+ currentTime
			assistant_speaks(speak)
			return	
		
		elif 'hello Sitara' in input or 'hi Sitara' in input:
			speak="Hello to you as well..hope you will like me as your personal voice assistant"
			assistant_speaks(speak)
			return
		
		elif 'are you a robot' in input or 'are you robot' in input:
			speak='I am just your assistant sitara not a robot. I am very helpful, please do not consider me a robot'
			assistant_speaks(speak)
			return
		
		elif "who made you" in input or "created you" in input:
			speak = "I have been created by Susmita Sahu."
			assistant_speaks(speak)
			return
		
		elif 'good job' in input or 'nice job' in input or 'you are working well' in input or 'kudos' in input:
			speak="Thank you so much.....It means a lot to me. Motivates me to do more"
			assistant_speaks(speak)
			return
		
		elif 'thank you' in input:
			speak='My pleasure..Hmmm...It feels nice to be a personal voice assistant'
			assistant_speaks(speak)
			return
			
		elif 'joke' in input:
			speak=pyjokes.get_joke(language='en', category='all')
			assistant_speaks(speak)
			text = get_audioJokes()
			if 'nice joke' in text or'good joke' in text or'cool joke' in text:
				assistant_speaks("Thank you...I am glad you liked it")
			elif "bad joke" in text or 'it can be better' in text or'lame joke' in text:
				assistant_speaks(" sorry, but I am trying.... trying to be a better joke cracker like humans. I hope you will understand")
			return

		elif "calculate"in input:
			input1=input.replace("calculate"," ")
			ans=eval_binary_expr(*(input1.split()))	
			speak="The answer is:{}".format(ans)
			assistant_speaks(speak)
			return

		elif 'open' in input:
			
			# another function to open
			# different application available
			open_application(input.lower())
			return

		else:

			assistant_speaks("I can search the web for you, Do you want to continue?")
			ans = get_audio()
			if 'yes' in str(ans) or 'yeah' in str(ans):
				search_web(input)
			else:
				return
	except :

		assistant_speaks("I don't understand, I can search the web for you, Do you want to continue?")
		ans = get_audio()
		if 'yes' in str(ans) or 'yeah' in str(ans):
			search_web(input)

def search_web(input):

	
	
	
	if 'search youtube' in input.lower():

		assistant_speaks("Opening in youtube")
		indx = input.lower().split().index('youtube')
		query = input.split()[indx + 1:]
		
		webbrowser.open("https://www.youtube.com/results?search_query=" + '+'.join(query))
		return

	elif 'wikipedia' in input.lower():

		assistant_speaks("Opening Wikipedia")
		indx = input.lower().split().index('wikipedia')
		query = input.split()[indx + 1:]
		webbrowser.open("https://en.wikipedia.org/wiki/" + '_'.join(query))		
		return
	elif 'google' in input:

		indx = input.lower().split().index('google')
		query = input.split()[indx + 1:]
		webbrowser.open("https://www.google.com/search?q=" + '+'.join(query))
		return

	else:
		try:
				
			if 'search' in input:

				indx = input.lower().split().index('search')
				index=indx.replace('search',' ')
				query = input.split()[index + 1:]
				webbrowser.open("https://www.google.com/search?q=google" + '+'.join(query))	
			
			else:
				webbrowser.open("https://www.google.com")	
			return
		except:
			webbrowser.open("https://www.google.com")

	
# function used to open application
# present inside the system.
def open_application(input):
	
	if "chrome" in input:
		assistant_speaks("Google Chrome")
		webbrowser.open("https://www.google.com")
		return
	elif 'open youtube' in input.lower():
		assistant_speaks("Opening youtube")
		webbrowser.open("https://www.youtube.com")
		return

	elif "word" in input:
		assistant_speaks("Opening Microsoft Word")
		
		os.startfile('C:/Program Files/Microsoft Office/root/Office16/WINWORD.EXE')
		return

	elif "excel" in input:
		assistant_speaks("Opening Microsoft Excel")
		os.startfile('C:/Program Files/Microsoft Office/root/Office16/excel.exe')
		return

	else:

		assistant_speaks("Application not available")
		return


def get_operator_fn(op):
    return {
        '+' : operator.add,
        '-' : operator.sub,
        'x' : operator.mul,
		'X' : operator.mul,
        'into' : operator.mul,
        'multiply' : operator.mul,
        'multiply by' : operator.mul,
        'multiplied by' : operator.mul,
        '/':operator.__truediv__,
        'divided by':operator.__truediv__,
        'divided' :operator.__truediv__,
        'Mod' : operator.mod,
        'mod' : operator.mod,
        '^' : operator.xor,
        }[op]

def eval_binary_expr(op1, oper, op2):
    op1,op2 = int(op1), int(op2)
    return get_operator_fn(oper)(op1, op2)
    


if __name__ == "__main__":
	
	assistant_speaks("Hello, I am your personal voice assistant Sitara. i can help you in to search information or search something in youtube or tell a joke or calculate or open an application.I can also tell you current date and time.")

	assistant_speaks("What is your name?")

	name ='Human'
	name = get_audio()
	assistant_speaks("Hello, " + name + '.')
	
	while(1):

		assistant_speaks("What can i do for you?")
		text = get_audio()

		if text == 0:
			continue

		if "exit" in str(text) or "bye" in str(text) or "sleep" in str(text):
			assistant_speaks("Ok bye, "+ name+'. I enjoyed talking with you.Humans are interesting by the way')
			
			break
		procesText(text)
		



